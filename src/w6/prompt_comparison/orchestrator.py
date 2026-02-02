"""
Orchestrator Layer - System Thinking Implementation
Routes requests to appropriate LLM provider with fallback logic
"""

import logging
from typing import Optional, List
from llm_providers import (
    call_azure_openai,
    call_zai_claude,
    LLMResponse,
    PROVIDERS
)

logging.basicConfig(level=logging.WARNING)  # Changed to WARNING to reduce verbosity
logger = logging.getLogger(__name__)


class LLMOrchestrator:
    """
    Orchestrator for managing LLM provider selection and execution
    Implements system-level thinking for provider routing
    """

    def __init__(self):
        self.providers = PROVIDERS
        logger.info(f"Orchestrator initialized with providers: {list(self.providers.keys())}")

    def run(self, prompt: str, provider: str) -> LLMResponse:
        """
        Execute prompt on specified provider

        Args:
            prompt: The prompt to execute
            provider: Provider name (azure, vertex, etc.)

        Returns:
            LLMResponse object
        """
        provider = provider.lower()

        if provider not in self.providers:
            logger.error(f"Unknown provider: {provider}")
            return LLMResponse(
                content=f"Error: Unknown provider '{provider}'. Available: {list(self.providers.keys())}",
                provider="orchestrator",
                metadata={"error": "unknown_provider"}
            )

        logger.info(f"Executing prompt on {provider}")

        try:
            provider_func = self.providers[provider]
            response = provider_func(prompt)
            logger.info(f"{provider} executed in {response.metadata.get('latency_seconds', 'N/A')}s")
            return response

        except Exception as e:
            logger.error(f"Execution failed on {provider}: {str(e)}")
            return LLMResponse(
                content=f"Execution error: {str(e)}",
                provider=provider,
                metadata={"error": str(e)}
            )

    def run_on_all_providers(self, prompt: str) -> List[LLMResponse]:
        """
        Run the same prompt on all available providers for comparison

        Args:
            prompt: The prompt to execute

        Returns:
            List of LLMResponse objects from all providers
        """
        import time
        results = []
        for provider_name in self.providers.keys():
            logger.info(f"Running on {provider_name}...")
            response = self.run(prompt, provider_name)
            results.append(response)
            # Add 2-second delay between API calls to avoid rate limiting
            time.sleep(2)

        return results

    def run_with_fallback(self, prompt: str, primary: str, fallback: str) -> LLMResponse:
        """
        Run prompt with automatic fallback if primary fails

        Args:
            prompt: The prompt to execute
            primary: Primary provider
            fallback: Fallback provider

        Returns:
            LLMResponse from primary or fallback
        """
        logger.info(f"Attempting primary provider: {primary}")

        primary_response = self.run(prompt, primary)

        # Check if primary had an error
        if "error" in primary_response.metadata:
            logger.warning(f"Primary provider {primary} failed, trying fallback: {fallback}")
            return self.run(prompt, fallback)

        return primary_response


# Singleton instance for easy import
orchestrator = LLMOrchestrator()


def run(prompt: str, provider: str) -> LLMResponse:
    """Convenience function for quick execution"""
    return orchestrator.run(prompt, provider)


def run_all(prompt: str) -> List[LLMResponse]:
    """Convenience function for running on all providers"""
    return orchestrator.run_on_all_providers(prompt)
