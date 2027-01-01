from django.core.cache import cache
from django.db import connections
from ninja import NinjaAPI

api = NinjaAPI(title="Kora Stay API", version="0.1.0")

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
        cache_key = "healthcheck:readiness"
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
