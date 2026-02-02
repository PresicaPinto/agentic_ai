"""
Marketing Insights Analyzer - Azure OpenAI Version
Analyzes customer feedback and extracts structured insights using GPT-4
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

# System prompt for structured output
SYSTEM_PROMPT = """You are a customer feedback analyzer. Analyze the feedback and return JSON with:
- sentiment (Positive/Negative/Neutral)
- themes (array of main topics mentioned)
- complaints (array of specific issues or problems)
- suggestions (array of improvement ideas requested)

Return ONLY valid JSON, no extra text.

Example:
{
  "sentiment": "Positive",
  "themes": ["Quality", "Delivery Speed"],
  "complaints": [],
  "suggestions": ["Add more color options"]
}"""


def analyze_feedback(feedback_text):
    """
    Analyze a single feedback using Azure OpenAI

    Args:
        feedback_text (str): Customer feedback text

    Returns:
        dict: Structured analysis with sentiment, themes, complaints, suggestions
    """
    try:
        deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

        response = client.chat.completions.create(
            model=deployment,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": feedback_text}
            ],
            temperature=0.3,  # Low temperature for consistent output
            response_format={"type": "json_object"}
        )

        result = response.choices[0].message.content
        return json.loads(result)

    except Exception as e:
        return {
            "error": str(e),
            "sentiment": "Unknown",
            "themes": [],
            "complaints": [],
            "suggestions": []
        }


def main():
    """
    Main function to analyze all feedback from test_data.txt
    """
    print("=" * 60)
    print("Marketing Insights Analyzer - Azure OpenAI Version")
    print("=" * 60)
    print()

    # Read test data
    print("Reading test data...")
    with open('test_data.txt', 'r', encoding='utf-8') as f:
        feedback_list = [line.strip() for line in f if line.strip()]

    print(f"Found {len(feedback_list)} feedback messages to analyze")
    print()

    # Process each feedback
    results = []
    total_start_time = time.time()

    for i, feedback in enumerate(feedback_list, 1):
        print(f"Analyzing feedback {i}/{len(feedback_list)}...")
        print(f"Text: {feedback[:60]}...")

        start_time = time.time()
        analysis = analyze_feedback(feedback)
        elapsed = time.time() - start_time

        result = {
            "feedback": feedback,
            "analysis": analysis,
            "processing_time_seconds": round(elapsed, 2)
        }
        results.append(result)

        # Display results
        if "error" not in analysis:
            print(f"  Sentiment: {analysis.get('sentiment', 'N/A')}")
            print(f"  Themes: {', '.join(analysis.get('themes', []))}")
            print(f"  Complaints: {len(analysis.get('complaints', []))} found")
            print(f"  Suggestions: {len(analysis.get('suggestions', []))} found")
        else:
            print(f"  ERROR: {analysis['error']}")

        print(f"  Time: {elapsed:.2f}s")
        print()

    total_elapsed = time.time() - total_start_time

    # Save results to JSON
    output_file = 'azure_openai_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("=" * 60)
    print(f"Analysis Complete!")
    print(f"Total time: {total_elapsed:.2f}s")
    print(f"Average time per feedback: {total_elapsed/len(feedback_list):.2f}s")
    print(f"Results saved to: {output_file}")
    print("=" * 60)

    # Display summary statistics
    print("\nSummary Statistics:")
    sentiment_counts = {"Positive": 0, "Negative": 0, "Neutral": 0}
    all_themes = []

    for result in results:
        analysis = result["analysis"]
        if "error" not in analysis:
            sentiment = analysis.get("sentiment", "Unknown")
            if sentiment in sentiment_counts:
                sentiment_counts[sentiment] += 1
            all_themes.extend(analysis.get("themes", []))

    print(f"\nSentiment Distribution:")
    for sentiment, count in sentiment_counts.items():
        print(f"  {sentiment}: {count}")

    print(f"\nTop Themes:")
    from collections import Counter
    theme_counts = Counter(all_themes)
    for theme, count in theme_counts.most_common(10):
        print(f"  {theme}: {count}")


if __name__ == "__main__":
    main()
