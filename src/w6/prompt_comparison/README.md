# LLM Provider Comparison System

A practical demonstration of comparing **Azure OpenAI (GPT-4)** and **z.ai (Claude)** using the same prompt to understand how infrastructure choices affect Generative AI applications.

## 🎯 Assignment Goal

Demonstrate that **system architecture matters more than prompt engineering** by:
- Using the **exact same prompt** on both providers
- Comparing measurable differences (latency, cost, tokens, quality)
- Understanding provider abstraction and orchestration patterns

## 📁 Project Structure

```
prompt_comparison/
├── .env.example              # Environment variables template
├── requirements.txt          # Python dependencies
├── prompt.txt                # The test prompt (constant across tests)
├── llm_providers.py         # Provider implementations
├── orchestrator.py          # Routing and fallback logic
├── main.py                  # Basic comparison script
├── advanced_comparison.py   # Detailed metrics and cost analysis
├── ARCHITECTURE.md          # System design documentation
└── README.md                # This file
```

## 🚀 Quick Start

### 1. Setup

```bash
# Navigate to project directory
cd D:\agentic_ai\src\w6\prompt_comparison

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Credentials

**Option A: Azure OpenAI + z.ai Claude**

Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

Edit `.env` and add your credentials:
```env
# Azure OpenAI
AZURE_OPENAI_API_KEY=your_actual_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4o

# z.ai (Claude)
ZAI_API_KEY=your_zai_api_key_here
ZAI_BASE_URL=https://api.z.ai/v1
ZAI_MODEL=claude-3-5-sonnet-20241022
```

**Getting Credentials:**

**Azure OpenAI:**
1. Go to https://portal.azure.com
2. Create OpenAI resource
3. Get API key and endpoint from Keys section
4. Deploy a model (e.g., gpt-4o)

**z.ai (Claude):**
1. Go to https://z.ai
2. Sign up for account
3. Get your API key from dashboard
4. That's it! Simple setup

### 3. Run Comparison

**Basic Comparison:**
```bash
python main.py
```

**Advanced Metrics (with cost analysis):**
```bash
python advanced_comparison.py
```

## 📊 What You'll See

### Output Example

```
╔═══════════════════════════════════════════════════════════════╗
║     LLM Provider Comparison System - Azure vs z.ai Claude   ║
╚═══════════════════════════════════════════════════════════════╝

📝 Prompt: Explain the importance of system architecture in Generative AI.

══════════════════════════════════════════════════════════════════════

AZURE OPENAI OUTPUT
--------------------------------------------------------------------------------
Provider: azure-openai
Latency: 1.234s
Tokens - Prompt: 15, Completion: 245, Total: 260
Finish Reason: stop
--------------------------------------------------------------------------------
Response:
[System architecture is crucial because...]

══════════════════════════════════════════════════════════════════════

Z.AI CLAUDE OUTPUT
--------------------------------------------------------------------------------
Provider: zai-claude
Latency: 0.987s
Tokens - Prompt: 15, Completion: 312, Total: 327
Finish Reason: STOP
--------------------------------------------------------------------------------
Response:
[Generative AI systems require robust architecture...]
```

### Generated Files

1. **comparison_results.json** - Full responses with metadata
2. **advanced_metrics.json** - Detailed cost analysis
3. **Console output** - Formatted comparison table

## 🔍 Key Comparisons

The system measures:

1. **Latency** - Response time in seconds
2. **Token Usage** - Input, output, and total tokens
3. **Cost** - Estimated cost per request
4. **Response Quality** - Length, structure, finish reason
5. **Reliability** - Error rates, timeout handling

## 🏗️ Architecture

See `ARCHITECTURE.md` for detailed system design.

**Flow:**
```
User → Main Script → Orchestrator → Providers → APIs → Responses → Metrics
```

**Key Components:**

1. **Provider Layer** (`llm_providers.py`)
   - Direct API communication
   - Authentication
   - Token counting
   - Error handling

2. **Orchestrator Layer** (`orchestrator.py`)
   - Provider selection
   - Fallback logic
   - Response standardization

3. **Execution Layer** (`main.py`, `advanced_comparison.py`)
   - User interface
   - Metrics calculation
   - Report generation

## 💡 Key Insights

### What You'll Learn

1. **Same Prompt ≠ Same Output**
   - Different providers interpret prompts differently
   - System architecture affects response quality

2. **Performance Varies**
   - Latency differences (0.5s - 3s range common)
   - Token efficiency varies by provider

3. **Cost Differences**
   - Azure OpenAI: ~$0.02 per 1K tokens
   - z.ai Claude: ~$0.018 per 1K tokens
   - Similar pricing, different value proposition

4. **Infrastructure Matters**
   - Rate limits differ
   - Timeout handling varies
   - Error messages differ

### System Thinking

This project demonstrates:

- ✅ **Provider Abstraction** - Clean separation of concerns
- ✅ **Observability** - Every response includes metadata
- ✅ **Scalability** - Easy to add new providers
- ✅ **Error Handling** - Graceful degradation
- ✅ **Cost Optimization** - Token and cost tracking

## 🔧 Customization

### Change the Prompt

Edit `prompt.txt`:
```
Your new prompt here
```

### Add a New Provider

In `llm_providers.py`:
```python
def call_anthropic(prompt: str) -> LLMResponse:
    # Implementation
    pass

PROVIDERS = {
    "azure": call_azure_openai,
    "zai": call_zai_claude,
    "anthropic": call_anthropic  # Add here
}
```

### Adjust Parameters

Modify temperature, max_tokens in provider functions:
```python
response = client.chat.completions.create(
    model=deployment_name,
    messages=[{"role": "user", "content": prompt}],
    temperature=0.7,  # Adjust creativity
    max_tokens=1000   # Adjust length
)
```

## 📝 Assignment Submission Checklist

- [x] Project structure created
- [x] Provider abstraction layer implemented
- [x] Orchestrator with fallback logic
- [x] Comparison metrics tracking
- [x] Architecture documentation
- [x] Cost analysis included
- [x] Same prompt tested on both providers
- [x] README with instructions

### What to Submit

1. **Code** - All Python files
2. **Results** - `comparison_results.json` from actual run
3. **Reflection** - 1-page document explaining:
   - What you observed
   - Why system architecture matters
   - Which provider you'd choose and why
   - Real-world implications

## 🚨 Troubleshooting

### Common Issues

**"Error: API key not configured"**
- Check `.env` file exists and has correct values
- Ensure you've run `load_dotenv()` in script

**"ModuleNotFoundError: No module named 'openai'"**
- Activate virtual environment
- Run `pip install -r requirements.txt`

**"QuotaExceededError"**
- Check your Azure/GCP quota limits
- May need to request quota increase

**"Authentication failed"**
- Verify API keys are correct
- Check service account JSON path for GCP
- Ensure API is enabled in cloud console

## 📚 Resources

- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [z.ai Platform](https://z.ai)
- [OpenAI Python Library](https://github.com/openai/openai-python)
- [Claude Documentation](https://docs.anthropic.com/)

## 🎓 Learning Objectives

After completing this assignment, you'll understand:

1. How to design provider-agnostic LLM systems
2. Why abstraction layers matter in AI applications
3. How to measure and compare LLM performance
4. The importance of system architecture in GenAI
5. Cost optimization strategies for AI applications

## 💬 Support

For questions or issues:
1. Check `ARCHITECTURE.md` for design questions
2. Review error messages carefully
3. Verify credentials in `.env`
4. Check API quotas in cloud consoles

---

**Assignment Takeaway:** In production Generative AI systems, **prompt engineering is only 20% of the battle**. The remaining 80% is system architecture: provider choice, orchestration, error handling, observability, and cost optimization. This project proves that empirically.
