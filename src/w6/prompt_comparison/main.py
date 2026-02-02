"""
Main Execution Script
Demonstrates LLM provider comparison with metrics
"""

import json
from orchestrator import run, run_all
from dotenv import load_dotenv
import os

load_dotenv()


def print_separator(char="=", length=80):
    """Print visual separator"""
    print(char * length)


def print_response(label: str, response):
    """Print formatted response with metadata"""
    print(f"\n{label}")
    print_separator("-")
    print(f"Provider: {response.provider}")
    print(f"Latency: {response.metadata.get('latency_seconds', 'N/A')}s")

    if "usage" in response.metadata:
        usage = response.metadata["usage"]
        print(f"Tokens - Prompt: {usage.get('prompt_tokens', 'N/A')}, "
              f"Completion: {usage.get('completion_tokens', 'N/A')}, "
              f"Total: {usage.get('total_tokens', 'N/A')}")

    print(f"Finish Reason: {response.metadata.get('finish_reason', 'N/A')}")
    print_separator("-")
    print("Response:")
    print(response.content)
    print_separator("=")


def main():
    """Main execution function"""
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║     LLM Provider Comparison System - Azure vs z.ai Claude   ║")
    print("╚═══════════════════════════════════════════════════════════════╝")

    # Load the prompt
    try:
        with open("prompt.txt", "r") as f:
            prompt = f.read().strip()
    except FileNotFoundError:
        print("Error: prompt.txt not found!")
        return

    print(f"\n📝 Prompt: {prompt}")
    print_separator()

    # Check if credentials are configured
    azure_key = os.getenv("AZURE_OPENAI_API_KEY")
    zai_key = os.getenv("ZAI_API_KEY")

    if not azure_key or azure_key == "your_azure_openai_key_here":
        print("\n⚠️  Warning: Azure OpenAI credentials not configured in .env")
        print("   Edit .env file and set AZURE_OPENAI_API_KEY")
        print_separator()

    if not zai_key or zai_key == "your_zai_api_key_here":
        print("\n⚠️  Warning: z.ai credentials not configured in .env")
        print("   Edit .env file and set ZAI_API_KEY")
        print_separator()

    # Option 1: Run on individual providers
    print("\n🔄 Running prompt on individual providers...\n")

    if azure_key and azure_key != "your_azure_openai_key_here":
        azure_response = run(prompt, "azure")
        print_response("AZURE OPENAI OUTPUT", azure_response)
    else:
        print("\n⏭️  Skipping Azure OpenAI (credentials not configured)")

    if zai_key and zai_key != "your_zai_api_key_here":
        claude_response = run(prompt, "zai")
        print_response("Z.AI CLAUDE OUTPUT", claude_response)
    else:
        print("\n⏭️  Skipping z.ai Claude (credentials not configured)")

    # Option 2: Run on all available providers
    print("\n🔄 Running on all configured providers...\n")
    responses = run_all(prompt)

    # Generate comparison report
    print("\n📊 COMPARISON REPORT")
    print_separator()

    comparison_data = []

    for resp in responses:
        if "error" not in resp.metadata:
            comparison_data.append({
                "provider": resp.provider,
                "latency_seconds": resp.metadata.get("latency_seconds", 0),
                "total_tokens": resp.metadata.get("usage", {}).get("total_tokens", 0),
                "finish_reason": resp.metadata.get("finish_reason", "N/A"),
                "response_length": len(resp.content)
            })

    # Print comparison table
    if comparison_data:
        print(f"{'Provider':<20} {'Latency (s)':<15} {'Tokens':<12} {'Length':<10} {'Finish':<10}")
        print_separator("-")

        for data in comparison_data:
            print(f"{data['provider']:<20} "
                  f"{data['latency_seconds']:<15.3f} "
                  f"{data['total_tokens']:<12} "
                  f"{data['response_length']:<10} "
                  f"{data['finish_reason']:<10}")

        # Calculate averages
        avg_latency = sum(d["latency_seconds"] for d in comparison_data) / len(comparison_data)
        avg_tokens = sum(d["total_tokens"] for d in comparison_data) / len(comparison_data)

        print_separator("-")
        print(f"{'AVERAGE':<20} {avg_latency:<15.3f} {avg_tokens:<12.1f}")

    # Save detailed results to JSON
    output_file = "comparison_results.json"
    results = {
        "prompt": prompt,
        "timestamp": str(os.popen("date").read().strip()),
        "responses": [
            {
                "provider": r.provider,
                "content": r.content,
                "metadata": r.metadata
            }
            for r in responses
        ]
    }

    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\n💾 Detailed results saved to: {output_file}")
    print_separator()
    print("\n✅ Comparison complete!")


if __name__ == "__main__":
    main()
