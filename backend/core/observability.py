import contextvars
import json
import logging
import sys

correlation_id = contextvars.ContextVar("correlation_id", default=None)


class KoraStayJsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "timestamp": self.formatTime(record, "%Y-%m-%dT%H:%M:%SZ"),
            "severity": record.levelname,
            "service": "django-core",
            "environment": getattr(record, "environment", "development"),
            "correlation_id": getattr(record, "correlation_id", correlation_id.get()),
            "logger": record.name,
            "message": record.getMessage(),
        }
        if hasattr(record, "task_context"):
            payload["task_context"] = record.task_context
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(payload, ensure_ascii=True)


def configure_structured_logging() -> None:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(KoraStayJsonFormatter())
    root = logging.getLogger()
    root.handlers[:] = [handler]
