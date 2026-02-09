import streamlit as st
import os
import json
import logging
import streamlit.components.v1 as components
import html

from openai import AzureOpenAI
from pydantic import BaseModel, ValidationError
from dotenv import load_dotenv
from jinja2 import Environment, FileSystemLoader

# --- Logging Setup ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler("app.log", mode="w"), logging.StreamHandler()]
)
logger = logging.getLogger(__name__)
logger = logging.getLogger(__name__)

# --- Config ---
st.set_page_config(layout="wide", page_title="AI Email Generator")
load_dotenv('../../../.env')

# --- Azure OpenAI Client ---
try:
    openai_client = AzureOpenAI(
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
        api_version=os.environ["AZURE_OPENAI_API_VERSION"]
    )
    AZURE_OPENAI_DEPLOYMENT_NAME = os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"]
except KeyError as e:
    st.error(f"Missing environment variable: {e}")
    st.stop()

jinja_env = Environment(loader=FileSystemLoader("."))

# --- Session State ---
if "generating" not in st.session_state:
    st.session_state.generating = False
if "generated_email_content" not in st.session_state:
    st.session_state.generated_email_content = ""
if "generated_raw_json" not in st.session_state:
    st.session_state.generated_raw_json = None
if "last_generated_tone" not in st.session_state:
    st.session_state.last_generated_tone = None

# --- Pydantic Model ---
class EmailContent(BaseModel):
    subject: str
    greeting: str
    body_introduction: str
    body_main_content: str
    call_to_action: str
    closing: str

# --- Functions ---
def generate_email_content(topic: str, recipient_name: str, tone: str):
    system_prompt = f"""
You are an expert email assistant.

Rules:
- Do not use clichés like "I hope this email finds you well".
- Sound natural and human.
- Write in paragraphs (no bullet points).
- Propose a clear next step.
- Output ONLY valid JSON.

Schema:
{json.dumps(EmailContent.model_json_schema(), indent=2)}
"""

    user_prompt = f"Recipient: {recipient_name}, Tone: {tone}, Topic: {topic}"

    try:
        response = openai_client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT_NAME,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7
        )

        validated = EmailContent.model_validate_json(
            response.choices[0].message.content
        )
        return validated, None

    except ValidationError:
        return None, "Invalid JSON from AI."
    except Exception as e:
        logger.error(e, exc_info=True)
        return None, "AI generation failed."


def render_email(content: EmailContent, sender_name: str) -> str:
    template = jinja_env.get_template("email_template.html")
    return template.render(**content.model_dump(), sender_name=sender_name)

# --- UI ---
st.title("📧 AI Email Generator")

col1, col2 = st.columns([0.45, 0.55])

with col1:
    st.subheader("1. Compose Email")

    recipient = st.text_input("Recipient Name", placeholder="Enter recipient name")
    sender = st.text_input("Your Name", placeholder="Enter your name")

    st.selectbox(
        "Email Tone",
        ("Professional", "Casual", "Persuasive", "Urgent"),
        key="tone"
    )


    topic = st.text_area(
        "What should the email be about?",
        placeholder="Example: Follow up on project timeline and discuss next steps",
        height=180
    )

    if st.button("🚀 Generate Email", use_container_width=True):
        if not topic.strip():
            st.warning("Please describe the email topic.")
        else:
            st.session_state.generating = True
            st.session_state.topic = topic
            st.session_state.recipient = recipient
            st.session_state.sender = sender
            st.rerun()

with col2:
    st.subheader("2. Generated Email")

    if st.session_state.generated_email_content:
        st.text_area(
            "Final Email (you can edit before copying):",
            st.session_state.generated_email_content,
            height=350,
            key="final_email_box"
        )

        safe_text = html.escape(st.session_state.generated_email_content)

        copy_button_html = f"""
        <button style="
            padding:10px 16px;
            font-size:16px;
            border-radius:8px;
            background-color:#4CAF50;
            color:white;
            border:none;
            cursor:pointer;"
            onclick="
                navigator.clipboard.writeText(`{safe_text}`);
                document.getElementById('copy-msg').innerText = '✅ Email copied to clipboard!';
            ">
            📋 Copy Email to Clipboard
        </button>

        <p id="copy-msg" style="color:green;font-weight:bold;margin-top:8px;"></p>
        """

        components.html(copy_button_html, height=100)

        with st.expander("Show AI JSON Output"):
            st.json(st.session_state.generated_raw_json)

# --- Generation ---
if st.session_state.generating:
    with st.spinner("Generating email..."):
        ai_content, error = generate_email_content(
            st.session_state.topic,
            st.session_state.recipient,
            st.session_state.tone
        )

        if error:
            st.error(error)
        else:
            ai_content.closing = ai_content.closing.replace("[Your Name]", "").strip().rstrip(",")

            final_email = render_email(ai_content, st.session_state.sender)
            st.session_state.generated_email_content = final_email
            st.session_state.generated_raw_json = ai_content.model_dump()
            st.session_state.last_generated_tone = st.session_state.tone

    st.session_state.generating = False
    st.rerun()
