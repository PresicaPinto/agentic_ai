# LLM Provider Comparison System - Architecture

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                              USER                                    │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         Main Execution Layer                         │
│  ┌──────────────┐  ┌──────────────────────┐  ┌───────────────────┐ │
│  │  main.py     │  │ advanced_comparison  │  │  prompt.txt       │ │
│  └──────────────┘  └──────────────────────┘  └───────────────────┘ │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                       Orchestrator Layer                             │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                   orchestrator.py                               │ │
│  │  • Provider Selection                                           │ │
│  │  • Load Balancing                                               │ │
│  │  • Fallback Logic                                               │ │
│  │  • Error Handling                                               │ │
│  └────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
            ┌──────────────────┴──────────────────┐
            │                                      │
            ▼                                      ▼
┌──────────────────────────┐        ┌──────────────────────────┐
│   Azure OpenAI Provider  │        │   Vertex AI Provider     │
│    llm_providers.py      │        │    llm_providers.py      │
│                          │        │                          │
│  • Authentication        │        │  • Authentication        │
│  • Rate Limiting         │        │  • Rate Limiting         │
│  • Token Counting        │        │  • Token Counting        │
│  • Error Handling        │        │  • Error Handling        │
└──────────┬───────────────┘        └──────────┬───────────────┘
           │                                   │
           ▼                                   ▼
┌──────────────────────┐          ┌──────────────────────┐
│   Azure OpenAI API   │          │   Google Cloud API   │
│   gpt-4o             │          │   gemini-1.5-pro     │
└──────────────────────┘          └──────────────────────┘
```

## Component Responsibilities

### 1. **Main Execution Layer** (`main.py`, `advanced_comparison.py`)
- **Purpose**: User-facing interface for running comparisons
- **Responsibilities**:
  - Load prompt from file
  - Display formatted output
  - Generate comparison reports
  - Calculate metrics and costs

### 2. **Orchestrator Layer** (`orchestrator.py`)
- **Purpose**: System-level thinking and provider management
- **Responsibilities**:
  - Route requests to appropriate provider
  - Implement fallback logic
  - Standardize response format
  - Handle errors gracefully

### 3. **Provider Layer** (`llm_providers.py`)
- **Purpose**: Direct communication with LLM APIs
- **Responsibilities**:
  - API authentication
  - Request/response handling
  - Token counting
  - Latency tracking
  - Error catching

## Data Flow

```
1. User initiates comparison
   ↓
2. main.py loads prompt from prompt.txt
   ↓
3. Orchestrator receives prompt + provider selection
   ↓
4. Orchestrator routes to llm_providers
   ↓
5. Provider makes API call (Azure or Vertex)
   ↓
6. Provider returns LLMResponse with metadata
   ↓
7. Orchestrator standardizes response
   ↓
8. Main formats and displays results
   ↓
9. Metrics calculated and saved to JSON
```

## Key Design Principles

### 1. **Separation of Concerns**
- Each layer has a single responsibility
- Providers don't know about orchestration logic
- Main script doesn't know about API details

### 2. **Provider Abstraction**
- Common interface (`LLMResponse`)
- Easy to add new providers
- No provider-specific code in upper layers

### 3. **Observability**
- Every response includes metadata
- Latency tracking built-in
- Token usage recorded
- Error handling preserves context

### 4. **Scalability**
- Add new providers by:
  1. Creating provider function
  2. Adding to PROVIDERS dict
  3. No changes to orchestrator needed

## Extensibility

### Adding a New Provider

```python
# In llm_providers.py
def call_anthropic(prompt: str) -> LLMResponse:
    # Implementation here
    pass

# Add to registry
PROVIDERS = {
    "azure": call_azure_openai,
    "vertex": call_vertex_ai,
    "anthropic": call_anthropic  # New provider
}
```

### Adding a New Metric

```python
# In advanced_comparison.py
def calculate_sentiment_score(self, response: str) -> float:
    # New metric implementation
    pass
```

## System Thinking in Action

### Why This Architecture Matters

1. **Same Prompt, Different Infra**: Demonstrates that identical prompts produce different results based on infrastructure

2. **Measurable Differences**: Each provider returns metadata allowing quantitative comparison

3. **System > Prompt**: Shows that prompt engineering is only one piece; infrastructure choice significantly impacts:
   - Response time
   - Token usage
   - Cost
   - Output quality
   - Rate limits

4. **Real-World Patterns**: Mirrors production systems where:
   - Providers need abstraction
   - Fallback logic is essential
   - Observability is critical
   - Cost optimization matters

## Comparison Dimensions

The system compares providers across:

1. **Performance**
   - Latency (response time)
   - Throughput capability
   - Consistency

2. **Cost**
   - Input token pricing
   - Output token pricing
   - Total cost per request

3. **Quality**
   - Response length
   - Content structure
   - Finish reasons

4. **Reliability**
   - Error rates
   - Timeout handling
   - Rate limiting behavior

## Future Enhancements

Potential additions:
1. Add more providers (Anthropic, Cohere, etc.)
2. Implement caching layer
3. Add A/B testing framework
4. Include streaming responses
5. Add batch processing
6. Implement provider health checks
7. Add rate limit handling with retries
8. Include response quality scoring

---

**Assignment Reflection**: This system demonstrates that in Generative AI applications, **system architecture** (provider choice, orchestration, error handling, observability) is often more important than individual prompt engineering.
