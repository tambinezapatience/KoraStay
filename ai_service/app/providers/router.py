import os
import time

from .base import ProviderError, ProviderRequest
from .gemini import GeminiAdapter
from .groq import GroqAdapter


class ProviderRouter:
    def __init__(self, gemini_api_key: str, gemini_model: str, groq_api_key: str, groq_model: str,
                 retry_limit: int = 2):
        self.allowed_models = {
            "gemini": {gemini_model},
            "groq": {groq_model},
        }
        self.adapters = {
            "gemini": GeminiAdapter(gemini_api_key, gemini_model),
            "groq": GroqAdapter(groq_api_key, groq_model),
        }
        self.retry_limit = retry_limit

    def validate(self, provider: str, model: str) -> None:
        if provider not in self.adapters:
            raise ValueError("Provider is not allowlisted")
        if model not in self.allowed_models[provider]:
            raise ValueError("Model is not allowlisted")

    def generate(self, provider: str, request: ProviderRequest):
        self.validate(provider, request.model)
        adapter = self.adapters[provider]
        attempts = 0
        while True:
            try:
                return adapter.generate(request)
            except ProviderError as exc:
                attempts += 1
                if not exc.retryable or attempts > self.retry_limit:
                    raise
                time.sleep(min(0.05 * (2 ** (attempts - 1)), 1.0))

    def generate_with_safe_fallback(self, provider: str, request: ProviderRequest):
        try:
            return self.generate(provider, request)
        except ProviderError as primary_error:
            if request.data_classification != "public" or not primary_error.retryable:
                raise
            fallback_provider = "groq" if provider == "gemini" else "gemini"
            fallback_model = (
                next(iter(self.allowed_models[fallback_provider]))
                if self.allowed_models[fallback_provider]
                else None
            )
            if not fallback_model:
                raise
            fallback_request = ProviderRequest(
                prompt=request.prompt,
                model=fallback_model,
                task=request.task,
                data_classification=request.data_classification,
                timeout_seconds=request.timeout_seconds,
            )
            return self.generate(fallback_provider, fallback_request)
