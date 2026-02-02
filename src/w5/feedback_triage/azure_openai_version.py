"""
Customer Feedback Triage System - Azure OpenAI Version
Automatically categorizes and prioritizes customer messages using GPT-4
"""

import os
import json
import time
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load environment variables
load_dotenv('../.env')

# Initialize Azure OpenAI client
client = AzureOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION")
)

# System prompt for triage
SYSTEM_PROMPT = """You are a customer message triage system. Classify the message and return JSON with:
- category: Complaint, Feature Request, Praise, or Question
- urgency: Low, Medium, or High
- action: Respond, Escalate, Ignore, or Forward
- reasoning: brief explanation (1 sentence)

URGENCY RULES:
- High: payment issues, security, legal, service outages, urgent language (ASAP, urgent)
- Medium: bugs, billing questions, feature requests
- Low: general questions, praise, suggestions

CATEGORY RULES:
- Complaint: Customer is unhappy, has a problem
- Feature Request: Customer wants new functionality
- Praise: Customer is happy, thanking or complimenting
- Question: Customer is asking for information

ACTION RULES:
- Escalate: High urgency issues (payment, security, legal)
- Respond: Most messages needing a reply
- Forward: Technical issues, billing questions
- Ignore: Spam, duplicates, praise (auto-respond)

Return ONLY valid JSON, no extra text."""


def triage_message(message_text):
    """
    Triage a single customer message using Azure OpenAI

    Args:
        message_text (str): Customer message

    Returns:
        dict: Triage decision with category, urgency, action, reasoning
    """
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
        return {
            "error": str(e),
            "category": "Unknown",
            "urgency": "Unknown",
            "action": "Respond",
            "reasoning": "Error during triage"
        }


def main():
    """
    Main function to triage all messages from test_data.txt
    """
    print("=" * 70)
    print("Customer Feedback Triage System - Azure OpenAI Version")
    print("=" * 70)
    print()

    # Read test data
    print("Reading test data...")
    with open('test_data.txt', 'r', encoding='utf-8') as f:
        messages = [line.strip() for line in f if line.strip()]

    print(f"Found {len(messages)} customer messages to triage")
    print()

    # Process each message
    results = []
    total_start_time = time.time()

    for i, message in enumerate(messages, 1):
        print(f"Triaging message {i}/{len(messages)}...")
        print(f"Text: {message[:60]}...")

        start_time = time.time()
        triage_decision = triage_message(message)
        elapsed = time.time() - start_time

        result = {
            "message": message,
            "triage": triage_decision,
            "processing_time_seconds": round(elapsed, 2)
        }
        results.append(result)

        # Display results
        if "error" not in triage_decision:
            print(f"  Category: {triage_decision.get('category', 'N/A')}")
            print(f"  Urgency: {triage_decision.get('urgency', 'N/A')}")
            print(f"  Action: {triage_decision.get('action', 'N/A')}")
            print(f"  Reasoning: {triage_decision.get('reasoning', 'N/A')}")
        else:
            print(f"  ERROR: {triage_decision['error']}")

        print(f"  Time: {elapsed:.2f}s")
        print()

    total_elapsed = time.time() - total_start_time

    # Save results to JSON
    output_file = 'triage_openai_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("=" * 70)
    print(f"Triage Complete!")
    print(f"Total time: {total_elapsed:.2f}s")
    print(f"Average time per message: {total_elapsed/len(messages):.2f}s")
    print(f"Results saved to: {output_file}")
    print("=" * 70)

    # Display summary statistics
    print("\nSummary Statistics:")

    category_counts = {"Complaint": 0, "Feature Request": 0, "Praise": 0, "Question": 0}
    urgency_counts = {"Low": 0, "Medium": 0, "High": 0}
    action_counts = {"Respond": 0, "Escalate": 0, "Ignore": 0, "Forward": 0}

    for result in results:
        triage = result["triage"]
        if "error" not in triage:
            cat = triage.get("category", "Unknown")
            urg = triage.get("urgency", "Unknown")
            act = triage.get("action", "Unknown")

            if cat in category_counts:
                category_counts[cat] += 1
            if urg in urgency_counts:
                urgency_counts[urg] += 1
            if act in action_counts:
                action_counts[act] += 1

    print(f"\nCategory Distribution:")
    for cat, count in category_counts.items():
        print(f"  {cat}: {count}")

    print(f"\nUrgency Distribution:")
    for urg, count in urgency_counts.items():
        print(f"  {urg}: {count}")

    print(f"\nAction Distribution:")
    for act, count in action_counts.items():
        print(f"  {act}: {count}")


if __name__ == "__main__":
    main()
