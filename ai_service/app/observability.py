import json
import logging
import re
import uuid
from contextvars import ContextVar

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

correlation_id: ContextVar[str | None] = ContextVar("correlation_id", default=None)
VALID_REQUEST_ID = re.compile(r"^[A-Za-z0-9._~-]{8,128}$")


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "timestamp": self.formatTime(record, "%Y-%m-%dT%H:%M:%SZ"),
            "severity": record.levelname,
            "service": "ai-service",
            "environment": getattr(record, "environment", "development"),
            "correlation_id": getattr(record, "correlation_id", correlation_id.get()),
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            payload["exception"] = "exception omitted"
        return json.dumps(payload, ensure_ascii=True)


def configure_logging() -> None:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    root = logging.getLogger()
    root.handlers[:] = [handler]
    root.setLevel(logging.INFO)


class CorrelationMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        incoming = request.headers.get("X-Correlation-ID", "")
        request_id = incoming if VALID_REQUEST_ID.fullmatch(incoming) else str(uuid.uuid4())
        correlation_id.set(request_id)
        request.state.correlation_id = request_id
        response = await call_next(request)
        response.headers["X-Correlation-ID"] = request_id
        return response
