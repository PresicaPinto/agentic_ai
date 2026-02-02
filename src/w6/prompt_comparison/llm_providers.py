"""
LLM Provider Abstraction Layer
Handles communication with Azure OpenAI and z.ai (Claude)
"""

import os
import time
from typing import Dict, Any
from openai import AzureOpenAI, OpenAI
from dotenv import load_dotenv

load_dotenv()


class LLMResponse:
    """Standardized response format across providers"""
    def __init__(self, content: str, provider: str, metadata: Dict[str, Any]):
        self.content = content
        self.provider = provider
        self.metadata = metadata


def call_azure_openai(prompt: str) -> LLMResponse:
    """
    Call Azure OpenAI API and return standardized response

    Args:
        prompt: The prompt text to send

    Returns:
        LLMResponse with content and metadata
    """
    start_time = time.time()

    try:
        client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01"),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
        )

        deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")

        response = client.chat.completions.create(
            model=deployment_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1000
        )

        end_time = time.time()

        # Extract metadata
        metadata = {
            "latency_seconds": round(end_time - start_time, 3),
            "model": deployment_name,
            "usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            },
            "finish_reason": response.choices[0].finish_reason
        }

        return LLMResponse(
            content=response.choices[0].message.content,
            provider="azure-openai",
            metadata=metadata
        )

    except Exception as e:
        return LLMResponse(
            content=f"Error calling Azure OpenAI: {str(e)}",
            provider="azure-openai",
            metadata={"error": str(e), "latency_seconds": round(time.time() - start_time, 3)}
        )


def call_zai_claude(prompt: str) -> LLMResponse:
    """
    Call z.ai API (Claude) and return standardized response

    Args:
        prompt: The prompt text to send

    Returns:
        LLMResponse with content and metadata
    """
    start_time = time.time()

    try:
        # z.ai uses OpenAI-compatible API
        client = OpenAI(
            api_key=os.getenv("ZAI_API_KEY"),
            base_url=os.getenv("ZAI_BASE_URL", "https://api.z.ai/v1")
        )

        model_name = os.getenv("ZAI_MODEL", "claude-3-5-sonnet-20241022")

        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1000
        )

        end_time = time.time()

        # Extract metadata
        metadata = {
            "latency_seconds": round(end_time - start_time, 3),
            "model": model_name,
            "usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            },
            "finish_reason": response.choices[0].finish_reason
        }

        return LLMResponse(
            content=response.choices[0].message.content,
            provider="zai-claude",
            metadata=metadata
        )

    except Exception as e:
        return LLMResponse(
            content=f"Error calling z.ai Claude: {str(e)}",
            provider="zai-claude",
            metadata={"error": str(e), "latency_seconds": round(time.time() - start_time, 3)}
        )


# Provider registry
PROVIDERS = {
    "azure": call_azure_openai,
    "azure-openai": call_azure_openai,
    "zai": call_zai_claude,
    "zai-claude": call_zai_claude,
    "claude": call_zai_claude
}


def get_available_providers() -> list:
    """Return list of available provider names"""
    return list(PROVIDERS.keys())
