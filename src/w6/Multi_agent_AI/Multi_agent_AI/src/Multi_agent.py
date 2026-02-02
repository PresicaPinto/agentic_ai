from openai import AzureOpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ===== Azure OpenAI Config =====
# Extract variables
API_KEY = os.getenv("API_KEY")
API_ENDPOINT = os.getenv("API_ENDPOINT")
API_DEPLOYMENT = os.getenv("API_DEPLOYMENT")
API_VERSION = os.getenv("API_VERSION")

# Optional safety check
if not all([API_KEY, API_ENDPOINT, API_DEPLOYMENT, API_VERSION]):
    raise ValueError("Missing one or more environment variables")

client = AzureOpenAI(
    api_key=API_KEY,
    api_version=API_VERSION,
    azure_endpoint=API_ENDPOINT
)

# ---------- Research Agent ----------
def research_agent(topic):
    prompt = f"""
    You are a Research Agent.
    Collect factual, verified background information about:
    Topic: {topic}
    Provide bullet points.
    """
    response = client.chat.completions.create(
        model=API_DEPLOYMENT,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return response.choices[0].message.content


# ---------- Summarizer Agent ----------
def summarizer_agent(research_text):
    prompt = f"""
    You are a Summarizer Agent.
    Extract only the most important points from the research below.
    Remove repetition and noise.

    Research:
    {research_text}
    """
    response = client.chat.completions.create(
        model=API_DEPLOYMENT,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return response.choices[0].message.content


# ---------- Reporter Agent ----------
def reporter_agent(summary_text):
    prompt = f"""
    You are a News Reporter Agent.
    Write a professional news article using the summary below.
    Maintain journalistic tone and structure.

    Summary:
    {summary_text}
    """
    response = client.chat.completions.create(
        model=API_DEPLOYMENT,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )
    return response.choices[0].message.content
