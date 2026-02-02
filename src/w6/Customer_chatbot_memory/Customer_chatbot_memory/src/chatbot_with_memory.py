import json
import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("API_KEY"),
    azure_endpoint=os.getenv("API_ENDPOINT"),
    api_version=os.getenv("API_VERSION")
)

DEPLOYMENT = os.getenv("API_DEPLOYMENT")

# -------------------------------
# JSON FILE SETUP
# -------------------------------
DATA_FILE = "chat_memory.json"

def load_memory():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({}, f)
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_memory(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Load memory at startup
memory_store = load_memory()

# -------------------------------
# MEMORY HELPERS
# -------------------------------
def get_customer_history(customer_id):
    return memory_store.get(customer_id, [])

def get_all_customer_ids():
    return list(memory_store.keys())

def find_similar_issue(customer_id, issue_type):
    history = memory_store.get(customer_id, [])
    for h in reversed(history):
        if h["issue_type"] == issue_type:
            return h
    return None

def save_conversation(customer_id, issue_type, issue, response):
    memory_store.setdefault(customer_id, []).append({
        "issue_type": issue_type,
        "issue": issue,
        "response": response,
        "status": "open"
    })
    save_memory(memory_store)

# -------------------------------
# PROMPT
# -------------------------------
PROMPT = """
Role:
You are a professional customer support agent.

Previous Similar Case:
{past_case}

Current Customer Query:
{query}

Product:
{product}

Issue Type:
{issue_type}

Instructions:
- Reuse earlier resolution if relevant
- Be polite and professional
- Max 120 words
"""

def generate_response(customer_id, query, product, issue_type):
    past_case = find_similar_issue(customer_id, issue_type)

    past_text = (
        f"Issue: {past_case['issue']}\nPrevious Resolution: {past_case['response']}"
        if past_case else "No similar past issue."
    )

    final_prompt = PROMPT.format(
        past_case=past_text,
        query=query,
        product=product,
        issue_type=issue_type
    )

    response = client.responses.create(
        model=DEPLOYMENT,
        input=final_prompt,
        temperature=0.3
    )

    output = response.output_text
    save_conversation(customer_id, issue_type, query, output)

    return output
