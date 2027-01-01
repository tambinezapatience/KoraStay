from django.core.cache import cache
from django.db import connections
from ninja import NinjaAPI, Schema
from ninja.errors import ValidationError


api = NinjaAPI(title="Kora Stay API", version="1.0.0", urls_namespace="api-v1")


class ErrorBody(Schema):
    code: str
    message: str
    request_id: str | None = None
    details: dict = {}


class ErrorResponse(Schema):
    error: ErrorBody


def error_response(request, code: str, message: str, status: int, details: dict | None = None):
    return api.create_response(
        request,
        {"error": {
            "code": code,
            "message": message,
            "request_id": getattr(request, "correlation_id", None),
            "details": details or {},
        }},
        status=status,
    )


@api.exception_handler(ValidationError)
def validation_error(request, exc):
    details = {}
    for error in getattr(exc, "errors", []):
        location = ".".join(str(part) for part in error.get("loc", ()) if part not in ("body",))
        if location:
            details[location] = error.get("msg", "Invalid value")
    return error_response(request, "VALIDATION_ERROR", "Request validation failed.", 422, details)


@api.exception_handler(Exception)
def unexpected_error(request, exc):
    return error_response(request, "INTERNAL_ERROR", "An unexpected error occurred.", 500)


@api.get("/health/live", tags=["Health"])
def liveness(request):
    return {"status": "ok", "service": "core-api"}


@api.get("/health/ready", tags=["Health"])
def readiness(request):
    checks = {"database": False, "redis": False}
    try:
        connections["default"].ensure_connection()
        checks["database"] = True
    except Exception:
        pass
    try:
        cache_key = "korastay:health:readiness"
        cache.set(cache_key, "ok", timeout=5)
        checks["redis"] = cache.get(cache_key) == "ok"
    except Exception:
        pass
    ready = all(checks.values())
    return api.create_response(
        request,
        {"status": "ok" if ready else "not_ready", "checks": checks},
        status=200 if ready else 503,
    )
