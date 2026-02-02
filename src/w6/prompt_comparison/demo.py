"""
Simple Demo Script - Just Run and See Output!
No setup needed if you have API keys
"""

import json
import os
import sys
from dotenv import load_dotenv
from orchestrator import run_all

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

load_dotenv()

print("=" * 80)
print("LLM COMPARISON: AZURE OPENAI vs Z.AI CLAUDE")
print("=" * 80)

# Check credentials
azure_key = os.getenv("AZURE_OPENAI_API_KEY")
zai_key = os.getenv("ZAI_API_KEY")

if not azure_key or azure_key == "your_azure_openai_key_here":
    print("\n⚠️  Azure OpenAI not configured")
if not zai_key or zai_key == "your_zai_api_key_here":
    print("⚠️  z.ai Claude not configured")

if not azure_key and not zai_key:
    print("\n❌ ERROR: No API keys configured!")
    print("Edit .env file and add your API keys")
    exit(1)

# Load prompt
with open("prompt.txt") as f:
    prompt = f.read()

print(f"\n📝 PROMPT:")
print(f"'{prompt}'")
print("\n" + "=" * 80)

# Run comparison
responses = run_all(prompt)

print("\nRESULTS:")
print("=" * 80)

for resp in responses:
    if "error" not in resp.metadata:
        print(f"\n🔵 {resp.provider.upper()}")
        print(f"⏱️  Latency: {resp.metadata['latency_seconds']}s")
        if "usage" in resp.metadata:
            print(f"📊 Tokens: {resp.metadata['usage']['total_tokens']}")
        print(f"\n💬 Response:")
        print(resp.content)  # Show FULL response
        print("-" * 80)

# Save results
results = {
    "prompt": prompt,
    "responses": [
        {
            "provider": r.provider,
            "content": r.content,
            "latency": r.metadata.get("latency_seconds", 0),
            "tokens": r.metadata.get("usage", {}).get("total_tokens", 0)
        }
        for r in responses if "error" not in r.metadata
    ]
}

with open("results.json", "w") as f:
    json.dump(results, f, indent=2)

print(f"\n✅ Results saved to: results.json")
print("=" * 80)
