"""
Advanced Comparison Metrics and Analysis
Provides detailed metrics and cost analysis for LLM providers
"""

import json
import time
from typing import Dict, List
from orchestrator import run_all
from dotenv import load_dotenv
import os

load_dotenv()


# Pricing (as of 2024 - approximate, in USD)
PRICING = {
    "azure-openai": {
        "gpt-4o": {
            "input_per_1k": 0.005,
            "output_per_1k": 0.015
        }
    },
    "zai-claude": {
        "claude-3-5-sonnet-20241022": {
            "input_per_1k": 0.003,
            "output_per_1k": 0.015
        }
    }
}


class ComparisonMetrics:
    """Advanced metrics calculator for LLM comparison"""

    def __init__(self):
        self.metrics = []

    def calculate_cost(self, provider: str, model: str, input_tokens: int, output_tokens: int) -> float:
        """Calculate cost in USD"""
        if provider not in PRICING:
            return 0.0

        if model not in PRICING[provider]:
            return 0.0

        pricing = PRICING[provider][model]
        input_cost = (input_tokens / 1000) * pricing["input_per_1k"]
        output_cost = (output_tokens / 1000) * pricing["output_per_1k"]

        return round(input_cost + output_cost, 6)

    def analyze_responses(self, responses: List) -> Dict:
        """Perform detailed analysis of responses"""
        analysis = {
            "providers_tested": len(responses),
            "successful": 0,
            "failed": 0,
            "total_latency": 0,
            "total_cost": 0,
            "provider_details": []
        }

        for resp in responses:
            detail = {
                "provider": resp.provider,
                "success": "error" not in resp.metadata,
                "latency_seconds": resp.metadata.get("latency_seconds", 0),
                "model": resp.metadata.get("model", "unknown")
            }

            if detail["success"]:
                usage = resp.metadata.get("usage", {})
                input_tokens = usage.get("prompt_tokens", 0)
                output_tokens = usage.get("completion_tokens", 0)

                detail["tokens"] = {
                    "input": input_tokens,
                    "output": output_tokens,
                    "total": usage.get("total_tokens", 0)
                }

                detail["cost"] = self.calculate_cost(
                    resp.provider,
                    detail["model"],
                    input_tokens,
                    output_tokens
                )

                detail["response_length"] = len(resp.content)
                detail["finish_reason"] = resp.metadata.get("finish_reason", "N/A")

                analysis["successful"] += 1
                analysis["total_latency"] += detail["latency_seconds"]
                analysis["total_cost"] += detail["cost"]

            else:
                detail["error"] = resp.metadata.get("error", "Unknown error")
                analysis["failed"] += 1

            analysis["provider_details"].append(detail)

        # Calculate averages
        if analysis["successful"] > 0:
            analysis["average_latency"] = round(
                analysis["total_latency"] / analysis["successful"], 3
            )
            analysis["average_cost"] = round(
                analysis["total_cost"] / analysis["successful"], 6
            )
        else:
            analysis["average_latency"] = 0
            analysis["average_cost"] = 0

        return analysis

    def print_detailed_report(self, analysis: Dict):
        """Print detailed comparison report"""
        print("\n" + "=" * 80)
        print("📊 DETAILED COMPARISON METRICS REPORT")
        print("=" * 80)

        print(f"\n📈 OVERALL STATISTICS")
        print("-" * 80)
        print(f"Providers Tested: {analysis['providers_tested']}")
        print(f"Successful: {analysis['successful']}")
        print(f"Failed: {analysis['failed']}")
        print(f"Total Cost: ${analysis['total_cost']:.6f}")
        print(f"Average Latency: {analysis['average_latency']}s")
        print(f"Average Cost per Call: ${analysis['average_cost']:.6f}")

        print(f"\n🔍 PROVIDER BREAKDOWN")
        print("-" * 80)

        for detail in analysis["provider_details"]:
            print(f"\n📌 {detail['provider'].upper()}")
            print(f"   Status: {'✅ Success' if detail['success'] else '❌ Failed'}")
            print(f"   Model: {detail['model']}")
            print(f"   Latency: {detail['latency_seconds']}s")

            if detail["success"]:
                print(f"   Tokens - Input: {detail['tokens']['input']}, "
                      f"Output: {detail['tokens']['output']}, "
                      f"Total: {detail['tokens']['total']}")
                print(f"   Response Length: {detail['response_length']} characters")
                print(f"   Cost: ${detail['cost']:.6f}")
                print(f"   Finish Reason: {detail['finish_reason']}")
            else:
                print(f"   Error: {detail['error']}")

        print("\n" + "=" * 80)
        print("💡 KEY INSIGHTS")
        print("=" * 80)

        if analysis["successful"] >= 2:
            # Find fastest
            successful_providers = [d for d in analysis["provider_details"] if d["success"]]
            fastest = min(successful_providers, key=lambda x: x["latency_seconds"])
            cheapest = min(successful_providers, key=lambda x: x["cost"])

            print(f"⚡ Fastest Provider: {fastest['provider']} ({fastest['latency_seconds']}s)")
            print(f"💰 Most Cost-Effective: {cheapest['provider']} (${cheapest['cost']:.6f})")

            # Token efficiency
            for detail in successful_providers:
                if detail["tokens"]["total"] > 0:
                    chars_per_token = detail["response_length"] / detail["tokens"]["total"]
                    print(f"📝 {detail['provider']}: {chars_per_token:.1f} chars/token")

        print("=" * 80 + "\n")


def run_advanced_comparison():
    """Run advanced comparison with detailed metrics"""
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║     Advanced LLM Comparison: Azure vs z.ai Claude           ║")
    print("╚═══════════════════════════════════════════════════════════════╝")

    # Load prompt
    try:
        with open("prompt.txt", "r") as f:
            prompt = f.read().strip()
    except FileNotFoundError:
        print("Error: prompt.txt not found!")
        return

    print(f"\n📝 Prompt: {prompt}\n")

    # Run on all providers
    print("🔄 Executing on all providers...")
    responses = run_all(prompt)

    # Calculate metrics
    metrics = ComparisonMetrics()
    analysis = metrics.analyze_responses(responses)

    # Print detailed report
    metrics.print_detailed_report(analysis)

    # Save to file
    output_file = "advanced_metrics.json"
    with open(output_file, "w") as f:
        json.dump(analysis, f, indent=2)

    print(f"💾 Detailed metrics saved to: {output_file}\n")


if __name__ == "__main__":
    run_advanced_comparison()
