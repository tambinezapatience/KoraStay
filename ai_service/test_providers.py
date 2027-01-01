import pytest

from app.providers.base import ProviderError, ProviderErrorKind, ProviderRequest, ProviderResponse, Usage
from app.providers.router import ProviderRouter


class StubAdapter:
    name = ""

    def __init__(self, name, response=None, error=None):
        self.name = name
        self.response = response
        self.error = error

    def generate(self, request):
        if self.error:
            raise self.error
        return self.response

    def health(self):
        return True


def test_allowlisted_model_is_enforced():
    router = ProviderRouter("", "gemini-model", "", "groq-model", retry_limit=0)
    with pytest.raises(ValueError):
        router.validate("gemini", "unapproved-model")


def test_successful_response_metadata_is_preserved():
    router = ProviderRouter("", "gemini-model", "", "groq-model", retry_limit=0)
    router.adapters["gemini"] = StubAdapter(
        "gemini",
        ProviderResponse("hello", "gemini", "gemini-model", Usage(3, 2), 25),
    )
    response = router.generate(
        "gemini",
        ProviderRequest("hello", "gemini-model"),
    )
    assert response.text == "hello"
    assert response.usage.input_tokens == 3
    assert response.latency_ms == 25


def test_permanent_provider_error_is_not_retried():
    router = ProviderRouter("", "gemini-model", "", "groq-model", retry_limit=3)
    router.adapters["gemini"] = StubAdapter(
        "gemini",
        error=ProviderError(ProviderErrorKind.AUTHENTICATION, "bad key"),
    )
    with pytest.raises(ProviderError):
        router.generate(
            "gemini",
            ProviderRequest("hello", "gemini-model"),
        )


def test_safe_fallback_is_blocked_for_restricted_data():
    router = ProviderRouter("", "gemini-model", "", "groq-model", retry_limit=0)
    router.adapters["gemini"] = StubAdapter(
        "gemini",
        error=ProviderError(ProviderErrorKind.OUTAGE, "offline", retryable=True),
    )
    with pytest.raises(ProviderError):
        router.generate_with_safe_fallback(
            "gemini",
            ProviderRequest("hello", "gemini-model", data_classification="restricted"),
        )
