from dataclasses import dataclass
from enum import Enum
from typing import Protocol


class ProviderErrorKind(str, Enum):
    AUTHENTICATION = "authentication"
    RATE_LIMIT = "rate_limit"
    QUOTA = "quota"
    TIMEOUT = "timeout"
    OUTAGE = "provider_outage"
    MALFORMED = "malformed_output"


class ProviderError(Exception):
    def __init__(self, kind: ProviderErrorKind, message: str, retryable: bool = False):
        super().__init__(message)
        self.kind = kind
        self.retryable = retryable


@dataclass(frozen=True)
class ProviderRequest:
    prompt: str
    model: str
    task: str = "chat"
    data_classification: str = "internal"
    timeout_seconds: float = 15.0


@dataclass(frozen=True)
class Usage:
    input_tokens: int | None = None
    output_tokens: int | None = None


@dataclass(frozen=True)
class ProviderResponse:
    text: str
    provider: str
    model: str
    usage: Usage
    latency_ms: int


class ProviderAdapter(Protocol):
    name: str
    def generate(self, request: ProviderRequest) -> ProviderResponse:
        ...

    def health(self) -> bool:
        ...
