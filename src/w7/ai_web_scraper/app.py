import streamlit as st
import sqlite3
import requests
from bs4 import BeautifulSoup
from openai import AzureOpenAI
import json
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError
from typing import List

# --- Configuration and Initialization ---

# Load environment variables from .env file
load_dotenv('../../../.env')

# Set up Azure OpenAI client
# Ensure the following environment variables are set in your .env file:
# AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY, AZURE_OPENAI_DEPLOYMENT_NAME, AZURE_OPENAI_API_VERSION
try:
    client = AzureOpenAI(
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
        api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    )
    AZURE_OPENAI_DEPLOYMENT_NAME = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
except KeyError as e:
    st.error(f"FATAL: Missing environment variable: {e}. Please check your .env file.")
    st.stop()


DB_NAME = "scraper_data.db"

# --- Pydantic Models for Output Validation ---
class SummaryOutput(BaseModel):
    title: str = Field(..., description="A concise and accurate title for the text.")
    one_sentence_summary: str = Field(
        ...,
        description="A single, compelling sentence that captures the main point."
    )
    key_points: List[str] = Field(
        ...,
        min_length=3,
        max_length=5,
        description="A list of 3 to 5 bullet points that summarize the most important information."
    )
    keywords: List[str] = Field(
        ...,
        min_length=5,
        max_length=7,
        description="A list of 5-7 relevant keywords or topics discussed in the text."
    )


# --- Database Functions ---

def init_db():
    """Initializes the SQLite database and creates the 'summaries' table if it doesn't exist."""
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS summaries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL UNIQUE,
                summary_json TEXT NOT NULL
            )
        """)
        conn.commit()
    except sqlite3.Error as e:
        st.error(f"Database error: {e}")
    finally:
        if conn:
            conn.close()


def get_summary_from_db(url: str):
    """Retrieves a summary from the database for a given URL, if it exists."""
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT summary_json FROM summaries WHERE url = ?", (url,))
        result = cursor.fetchone()
        return json.loads(result[0]) if result else None
    except (sqlite3.Error, json.JSONDecodeError) as e:
        st.warning(f"Could not retrieve from DB for URL '{url}': {e}")
        return None
    finally:
        if conn:
            conn.close()


def save_summary_to_db(url: str, summary_data: dict):
    """Saves a new summary to the database."""
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO summaries (url, summary_json) VALUES (?, ?)",
            (url, json.dumps(summary_data))
        )
        conn.commit()
    except sqlite3.Error as e:
        st.error(f"Failed to save summary to database: {e}")
    finally:
        if conn:
            conn.close()


# --- Core Application Logic ---

def fetch_and_clean_content(url: str) -> tuple[str | None, str | None]:
    """
    Fetches a URL and extracts clean text content.

    Returns:
        A tuple containing the cleaned text (str) and an error message (None) on success,
        or (None, str) on failure.
    """
    try:
        # A user-agent can help avoid simple scrap-blocking
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'lxml')

        for script_or_style in soup(['script', 'style', 'header', 'footer', 'nav', 'aside']):
            script_or_style.decompose()

        main_parent = max(
            soup.find_all(['main', 'article', 'div']),
            key=lambda tag: len(tag.get_text(strip=True)),
            default=soup
        )
        text = main_parent.get_text(separator=' ', strip=True)
        cleaned_text = ' '.join(text.split())

        if not cleaned_text:
            return None, "The content of the page is empty or could not be read. Please try a different URL."

        return cleaned_text, None

    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 403:
            return None, "This website blocks automated scraping (Error 403: Forbidden). Please try another URL."
        if e.response.status_code == 404:
            return None, "The page could not be found (Error 404: Not Found). Please check the URL."
        return None, f"Failed to retrieve the page. Server responded with: {e.response.status_code}."

    except requests.exceptions.Timeout:
        return None, "The request timed out. The website might be slow or down. Please try again later."

    except requests.RequestException as e:
        return None, f"A network error occurred: {e}. Please check your connection and the URL."


def generate_structured_summary(content: str) -> tuple[dict | None, str | None]:
    """
    Generates a structured JSON summary using Azure OpenAI and validates it with Pydantic.

    Returns:
        A tuple containing the summary (dict) and an error message (None) on success,
        or (None, str) on failure.
    """
    system_prompt = f"""
    You are an expert summarizer. Your task is to analyze the provided text and generate a structured JSON object.
    The JSON object must strictly conform to the following Pydantic schema:

     {json.dumps(SummaryOutput.model_json_schema(), indent=2)}

    Ensure your output is a single, valid JSON object with no other text or formatting.
    """

    # Heuristic: Trim content to avoid exceeding token limits
    max_chars = 15000  # Approx. 3.7k tokens, leaving room for response.
    if len(content) > max_chars:
        content = content[:max_chars]

    try:
        response = client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT_NAME,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": content},
            ],
            temperature=0.2,
        )

        summary_json_string = response.choices[0].message.content

        # Use Pydantic to parse and validate the AI's output
        validated_summary = SummaryOutput.model_validate_json(summary_json_string)

        return validated_summary.model_dump(), None  # Return as a dictionary

    except ValidationError as e:
        # Pydantic validation failed
        print(f"Pydantic validation error: {e}")
        return None, (
            "The AI model returned a summary that did not match the required structure. "
            f"Details: {e.errors()}"
        )

    except json.JSONDecodeError:
        return None, (
            "The AI model returned a malformed response that could not be read as JSON. "
            "This is often a temporary issue. Please try again."
        )

    except Exception as e:
        # Catch any other unexpected errors during the AI call
        print(f"An unexpected OpenAI API error occurred: {e}")
        return None, (
            "An unexpected error occurred while communicating with the AI model. "
            "Please try again later."
        )

def display_summary_card(summary: dict):
    """Takes a summary dictionary and displays it in a visually appealing card."""
    st.subheader(summary.get("title", "No Title"))
    st.markdown(f"**{summary.get('one_sentence_summary', '')}**")

    st.markdown("---")
    st.markdown("##### Key Points:")
    for point in summary.get("key_points", []):
        st.markdown(f"- {point}")

    st.markdown("---")
    st.markdown("##### Keywords:")
    # Create a visual tag/chip effect for keywords
    keywords_html = "".join([
        f'<span style="background-color: #eef; color: #333; border-radius: 12px; '
        f'padding: 5px 10px; margin: 3px; display: inline-block;">{keyword}</span>'
        for keyword in summary.get("keywords", [])
    ])
    st.markdown(keywords_html, unsafe_allow_html=True)


# --- Streamlit User Interface ---
st.set_page_config(layout="wide", page_title="AI Web Scraper & Summarizer")
st.title("🤖 AI Web Scraper and Summarizer")

# Initialize session state to track if a process is running
if 'running' not in st.session_state:
    st.session_state.running = False

def set_running_state(state: bool):
    st.session_state.running = state

# --- Main App Logic ---

url_input = st.text_input(
    "Enter a website URL to summarize:",
    placeholder="https://example.com/article",
    disabled=st.session_state.running  # Disable input while running
)

if st.button("Generate Summary", disabled=st.session_state.running):
    # Basic URL validation
    if not url_input or not url_input.startswith("http"):
        st.warning("Please enter a valid URL (e.g., https://...).")
    else:
        set_running_state(True)
        # Create placeholders for progress bar and status updates
        progress_bar = st.progress(0, text="Initializing...")
        status_placeholder = st.empty()

        # 1. Check database first
        status_placeholder.text("Checking database for existing summary...")
        progress_bar.progress(10, text="Checking database...")
        summary, db_error = get_summary_from_db(url_input), None

        if db_error:
            status_placeholder.error(db_error)
            set_running_state(False)  # Reset state on error
        elif summary:
            progress_bar.progress(100, text="Complete!")
            status_placeholder.success("🎉 Summary found in database!")
            display_summary_card(summary)
            set_running_state(False)  # Reset state
        else:
            # 2. If not in DB, start the full process
            status_placeholder.info("No existing summary found. Starting fresh analysis...")

            # --- Step 1: Fetch and Clean ---
            progress_bar.progress(25, text="Step 1/3: Fetching and cleaning content...")
            main_content, error_msg = fetch_and_clean_content(url_input)

            if error_msg:
                status_placeholder.error(f"**Content Error:** {error_msg}")
                set_running_state(False)
            else:
                # --- Step 2: Generate Summary ---
                progress_bar.progress(50, text="Step 2/3: Generating summary with AI...")
                new_summary, error_msg = generate_structured_summary(main_content)

                if error_msg:
                    status_placeholder.error(f"**AI Error:** {error_msg}")
                    set_running_state(False)
                else:
                    # --- Step 3: Save to DB ---
                    progress_bar.progress(75, text="Step 3/3: Saving summary to database...")
                    save_summary_to_db(url_input, new_summary)

                    progress_bar.progress(100, text="Complete!")
                    status_placeholder.success("✅ Summary generated and saved successfully!")
                    display_summary_card(new_summary)
                    set_running_state(False)  # Reset state on success

# This block handles the disabling/enabling of the button by forcing a rerun
if st.session_state.running:
    st.rerun()
