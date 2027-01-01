import time

from .base import ProviderAdapter, ProviderError, ProviderErrorKind, ProviderRequest, ProviderResponse, Usage


class GroqAdapter(ProviderAdapter):
    name = "groq"

    def __init__(self, api_key: str, default_model: str):
        self.api_key = api_key
        self.default_model = default_model

    def generate(self, request: ProviderRequest) -> ProviderResponse:
        if not self.api_key:
            raise ProviderError(ProviderErrorKind.AUTHENTICATION, "Groq API key is not configured")
        started = time.monotonic()
        try:
            from groq import Groq
            client = Groq(api_key=self.api_key)
            result = client.chat.completions.create(
                model=request.model,
                messages=[{"role": "user", "content": request.prompt}],
                timeout=request.timeout_seconds,
            )
            text = result.choices[0].message.content if result.choices else None
            if not isinstance(text, str) or not text.strip():
                raise ProviderError(ProviderErrorKind.MALFORMED, "Groq returned an empty response")
            usage_meta = getattr(result, "usage", None)
            usage = Usage(
                input_tokens=getattr(usage_meta, "prompt_tokens", None),
                output_tokens=getattr(usage_meta, "completion_tokens", None),
            )
            return ProviderResponse(
                text=text,
                provider=self.name,
                model=request.model,
                usage=usage,
                latency_ms=int((time.monotonic() - started) * 1000),
            )
        except ProviderError:
            raise
        except TimeoutError as exc:
            raise ProviderError(ProviderErrorKind.TIMEOUT, "Groq timed out", retryable=True) from exc
        except Exception as exc:
            message = str(exc).lower()
            if "429" in message or "rate" in message:
                kind = ProviderErrorKind.RATE_LIMIT
                retryable = True
            elif "quota" in message or "insufficient_quota" in message:
                kind = ProviderErrorKind.QUOTA
                retryable = False
            elif "401" in message or "403" in message or "api key" in message:
                kind = ProviderErrorKind.AUTHENTICATION
                retryable = False
            else:
                kind = ProviderErrorKind.OUTAGE
                retryable = True
            raise ProviderError(kind, "Groq request failed", retryable=retryable) from exc

    def health(self) -> bool:
        return bool(self.api_key)
