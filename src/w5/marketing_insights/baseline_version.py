"""
Marketing Insights Analyzer - Baseline Version
Analyzes customer feedback using simple keyword matching (no AI)
"""

import json
import time
from collections import Counter


def analyze_feedback_baseline(feedback_text):
    """
    Analyze feedback using keyword matching (baseline approach)

    Args:
        feedback_text (str): Customer feedback text

    Returns:
        dict: Structured analysis with sentiment, themes, complaints, suggestions
    """
    text_lower = feedback_text.lower()

    # Sentiment analysis using keyword matching
    positive_words = [
        'love', 'amazing', 'great', 'awesome', 'fantastic', 'incredible',
        'thank', 'best', 'highly recommended', 'awesome', 'fantastic', 'good',
        'nice', 'helpful', 'recommended', 'saved', 'highly'
    ]

    negative_words = [
        'hate', 'terrible', 'worst', 'crash', 'slow', 'expensive',
        'frustrating', 'ridiculous', 'waste', 'unacceptable', 'never',
        'does not work', 'rude', 'nothing', 'disappointed'
    ]

    # Count positive and negative words
    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)

    # Determine sentiment
    if positive_count > negative_count:
        sentiment = "Positive"
    elif negative_count > positive_count:
        sentiment = "Negative"
    else:
        # Check for neutral indicators
        if any(word in text_lower for word in ['ok', 'okay', 'average', '3/5', 'neutral']):
            sentiment = "Neutral"
        elif positive_count == 0 and negative_count == 0:
            sentiment = "Neutral"
        else:
            sentiment = "Neutral"

    # Theme extraction using keyword matching
    theme_keywords = {
        "App Stability": ['crash', 'bug', 'broken', 'freeze', 'login', 'app'],
        "Quality": ['quality', 'build', 'material', 'durability'],
        "Customer Service": ['customer service', 'support', 'helpful', 'rude', 'team'],
        "Delivery Speed": ['delivery', 'shipping', 'fast', 'slow', 'arrived'],
        "Pricing": ['price', 'expensive', 'cheap', 'cost', 'value', 'money', 'affordable'],
        "Features": ['feature', 'update', 'functionality', 'options'],
        "User Interface": ['interface', 'design', 'dark mode', 'ui', 'look'],
        "Ease of Use": ['easy', 'simple', 'difficult', 'complicated', 'user friendly']
    }

    themes = []
    for theme, keywords in theme_keywords.items():
        if any(keyword in text_lower for keyword in keywords):
            themes.append(theme)

    # Complaint extraction using keyword matching
    complaint_keywords = [
        'crash', 'broken', 'failed', 'slow', 'expensive', 'rude', 'terrible',
        'worst', 'frustrating', 'unacceptable', 'does not work', 'waste',
        'disappointed', 'never again', 'bug', 'error', 'freeze'
    ]

    complaints = []
    for keyword in complaint_keywords:
        if keyword in text_lower:
            # Find the context around the keyword
            words = feedback_text.split()
            for i, word in enumerate(words):
                if keyword in word.lower():
                    # Get surrounding words for context
                    start = max(0, i - 3)
                    end = min(len(words), i + 4)
                    context = ' '.join(words[start:end])
                    complaints.append(context)
                    break

    # Remove duplicate complaints
    complaints = list(set(complaints))

    # Suggestion extraction using keyword matching
    suggestion_keywords = [
        'add', 'feature', 'would be great', 'please add', 'need', 'request',
        'should have', 'improve', 'wish'
    ]

    suggestions = []
    for keyword in suggestion_keywords:
        if keyword in text_lower:
            # Find the context around the keyword
            words = feedback_text.split()
            for i, word in enumerate(words):
                if keyword in word.lower():
                    # Get surrounding words for context
                    start = max(0, i - 3)
                    end = min(len(words), i + 4)
                    context = ' '.join(words[start:end])
                    suggestions.append(context)
                    break

    # Remove duplicate suggestions
    suggestions = list(set(suggestions))

    return {
        "sentiment": sentiment,
        "themes": themes if themes else ["General"],
        "complaints": complaints[:5],  # Limit to top 5
        "suggestions": suggestions[:5]  # Limit to top 5
    }


def main():
    """
    Main function to analyze all feedback using baseline approach
    """
    print("=" * 60)
    print("Marketing Insights Analyzer - Baseline Version")
    print("(Using keyword matching, no AI)")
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
        analysis = analyze_feedback_baseline(feedback)
        elapsed = time.time() - start_time

        result = {
            "feedback": feedback,
            "analysis": analysis,
            "processing_time_seconds": round(elapsed, 4)  # Very fast!
        }
        results.append(result)

        # Display results
        print(f"  Sentiment: {analysis['sentiment']}")
        print(f"  Themes: {', '.join(analysis['themes'])}")
        print(f"  Complaints: {len(analysis['complaints'])} found")
        print(f"  Suggestions: {len(analysis['suggestions'])} found")
        print(f"  Time: {elapsed:.4f}s")
        print()

    total_elapsed = time.time() - total_start_time

    # Save results to JSON
    output_file = 'baseline_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("=" * 60)
    print(f"Analysis Complete!")
    print(f"Total time: {total_elapsed:.4f}s")
    print(f"Average time per feedback: {total_elapsed/len(feedback_list):.4f}s")
    print(f"Results saved to: {output_file}")
    print("=" * 60)

    # Display summary statistics
    print("\nSummary Statistics:")
    sentiment_counts = {"Positive": 0, "Negative": 0, "Neutral": 0}
    all_themes = []

    for result in results:
        analysis = result["analysis"]
        sentiment = analysis.get("sentiment", "Unknown")
        if sentiment in sentiment_counts:
            sentiment_counts[sentiment] += 1
        all_themes.extend(analysis.get("themes", []))

    print(f"\nSentiment Distribution:")
    for sentiment, count in sentiment_counts.items():
        print(f"  {sentiment}: {count}")

    print(f"\nTop Themes:")
    theme_counts = Counter(all_themes)
    for theme, count in theme_counts.most_common(10):
        print(f"  {theme}: {count}")


if __name__ == "__main__":
    main()
