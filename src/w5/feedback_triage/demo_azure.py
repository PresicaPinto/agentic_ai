"""
DEMO VERSION - Customer Feedback Triage System
Uses 10 test messages for quick presentation demo (3-5 minutes)
"""

import os
import json
import time
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv('../.env')

client = AzureOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION")
)

SYSTEM_PROMPT = """You are a customer message triage system. Classify the message and return JSON with:
- category: Complaint, Feature Request, Praise, or Question
- urgency: Low, Medium, or High
- action: Respond, Escalate, Ignore, or Forward
- reasoning: brief explanation (1 sentence)

URGENCY RULES:
- High: payment issues, security, legal, service outages, urgent language (ASAP, urgent)
- Medium: bugs, billing questions, feature requests
- Low: general questions, praise, suggestions

Return ONLY valid JSON, no extra text."""

def triage_message(message_text):
    try:
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        response = client.chat.completions.create(
            model=deployment,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message_text}
            ],
            temperature=0.3,
            response_format={"type": "json_object"}
        )
        result = response.choices[0].message.content
        return json.loads(result)
    except Exception as e:
        return {"error": str(e), "category": "Unknown", "urgency": "Unknown", "action": "Respond", "reasoning": "Error"}

def main():
    print("=" * 70)
    print("DEMO: Customer Feedback Triage System (10 messages)")
    print("=" * 70)
    print()

    with open('test_data_demo.txt', 'r', encoding='utf-8') as f:
        messages = [line.strip() for line in f if line.strip()]

    print(f"Triaging {len(messages)} customer messages...\n")

    results = []
    for i, message in enumerate(messages, 1):
        print(f"[{i}/{len(messages)}] {message[:60]}...")
        start_time = time.time()
        triage = triage_message(message)
        elapsed = time.time() - start_time

        result = {"message": message, "triage": triage, "time": round(elapsed, 2)}
        results.append(result)

        if "error" not in triage:
            print(f"  → {triage.get('category')} | {triage.get('urgency')} | {triage.get('action')}")
        print()

    # Save
    with open('demo_triage_results.json', 'w') as f:
        json.dump(results, f, indent=2)

    print("=" * 70)
    print("✅ Demo Complete! Results saved to demo_triage_results.json")
    print("=" * 70)

if __name__ == "__main__":
    main()
