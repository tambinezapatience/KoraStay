import httpx
from fastapi import FastAPI, Response

from .config import settings
from .observability import CorrelationMiddleware, configure_logging
from .routes import router

configure_logging()

app = FastAPI(
    title="Kora Stay AI Service",
    version="1.0.0",
    description="Authenticated AI provider boundary. Agent orchestration is introduced in later phases.",
)
app.add_middleware(CorrelationMiddleware)
app.include_router(router)


@app.get("/health/live", tags=["Health"])
async def liveness() -> dict[str, str]:
    return {"status": "ok", "service": "ai-service"}


@app.get("/health/ready", tags=["Health"])
async def readiness(response: Response) -> dict:
    checks = {"django": True}
    if settings.ai_service_require_django:
        checks["django"] = False
        if settings.django_internal_url:
            try:
                async with httpx.AsyncClient(timeout=3.0) as client:
                    django_response = await client.get(
                        f"{settings.django_internal_url.rstrip('/')}/api/v1/health/live"
                    )
                    checks["django"] = django_response.status_code == 200
            except httpx.HTTPError:
                checks["django"] = False
    ready = all(checks.values())
    if not ready:
        response.status_code = 503
    return {"status": "ok" if ready else "not_ready", "service": "ai-service", "checks": checks}
