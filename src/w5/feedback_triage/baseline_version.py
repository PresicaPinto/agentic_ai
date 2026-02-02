"""
Customer Feedback Triage System - Baseline Version
Uses keyword matching to categorize and prioritize customer messages (no AI)
"""

import json
import time


def triage_baseline(message_text):
    """
    Triage customer message using keyword matching (baseline approach)

    Args:
        message_text (str): Customer message

    Returns:
        dict: Triage decision with category, urgency, action, reasoning
    """
    msg_lower = message_text.lower()

    # Category rules
    if any(word in msg_lower for word in ['crash', 'broken', 'failed', 'refund', 'rude', 'disappointed', 'unacceptable', 'horrible', 'waste', 'terrible', 'worst']):
        category = "Complaint"
    elif any(word in msg_lower for word in ['add', 'feature', 'would be great', 'please add', 'feature request', 'integration', 'functionality']):
        category = "Feature Request"
    elif any(word in msg_lower for word in ['love', 'amazing', 'thank', 'great', 'awesome', 'best', 'grateful', 'awesome', 'fantastic']):
        category = "Praise"
    elif any(word in msg_lower for word in ['how', 'what', 'when', 'where', 'is there', 'can i', 'does this', '?']):
        category = "Question"
    else:
        category = "Question"  # default

    # Urgency rules
    if any(word in msg_lower for word in ['payment', 'charged', 'urgent', 'asap', 'security', 'legal', 'unacceptable', 'horrible']):
        urgency = "High"
    elif any(word in msg_lower for word in ['crash', 'bug', 'refund', 'billing', 'broken', 'failed']):
        urgency = "Medium"
    else:
        urgency = "Low"

    # Action rules
    if urgency == "High":
        action = "Escalate"
    elif category == "Praise" and urgency == "Low":
        action = "Ignore"  # or auto-respond
    elif category == "Feature Request" or any(word in msg_lower for word in ['billing', 'technical']):
        action = "Forward"
    else:
        action = "Respond"

    # Reasoning
    reasoning = f"Classified as {category} with {urgency} urgency based on keyword matching"

    return {
        "category": category,
        "urgency": urgency,
        "action": action,
        "reasoning": reasoning
    }


def main():
    """
    Main function to triage all messages using baseline approach
    """
    print("=" * 70)
    print("Customer Feedback Triage System - Baseline Version")
    print("(Using keyword matching, no AI)")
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
        triage_decision = triage_baseline(message)
        elapsed = time.time() - start_time

        result = {
            "message": message,
            "triage": triage_decision,
            "processing_time_seconds": round(elapsed, 4)
        }
        results.append(result)

        # Display results
        print(f"  Category: {triage_decision['category']}")
        print(f"  Urgency: {triage_decision['urgency']}")
        print(f"  Action: {triage_decision['action']}")
        print(f"  Reasoning: {triage_decision['reasoning']}")
        print(f"  Time: {elapsed:.4f}s")
        print()

    total_elapsed = time.time() - total_start_time

    # Save results to JSON
    output_file = 'triage_baseline_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("=" * 70)
    print(f"Triage Complete!")
    print(f"Total time: {total_elapsed:.4f}s")
    print(f"Average time per message: {total_elapsed/len(messages):.4f}s")
    print(f"Results saved to: {output_file}")
    print("=" * 70)

    # Display summary statistics
    print("\nSummary Statistics:")

    category_counts = {"Complaint": 0, "Feature Request": 0, "Praise": 0, "Question": 0}
    urgency_counts = {"Low": 0, "Medium": 0, "High": 0}
    action_counts = {"Respond": 0, "Escalate": 0, "Ignore": 0, "Forward": 0}

    for result in results:
        triage = result["triage"]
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
