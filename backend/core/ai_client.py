import time
import jwt
import httpx

from django.conf import settings


def issue_service_token(*, correlation_id: str | None = None, actor_identity: str = "django-core",
                         hotel_id: int | None = None, branch_id: int | None = None) -> str:
    now = int(time.time())
    payload = {
        "iss": settings.INTERNAL_SERVICE_ISSUER,
        "aud": settings.INTERNAL_SERVICE_AUDIENCE,
        "iat": now,
        "exp": now + settings.INTERNAL_SERVICE_TTL_SECONDS,
        "sub": actor_identity,
        "hotel_id": hotel_id,
        "branch_id": branch_id,
        "correlation_id": correlation_id,
    }
    return jwt.encode(payload, settings.INTERNAL_SERVICE_TOKEN_SECRET, algorithm="HS256")


def generate_ai(*, message: str, actor_identity: str = "django-core",
                hotel_id: int | None = None, branch_id: int | None = None,
                correlation_id: str | None = None, timeout: float = 10.0) -> dict:
    token = issue_service_token(
        correlation_id=correlation_id,
        actor_identity=actor_identity,
        hotel_id=hotel_id,
        branch_id=branch_id,
    )
    headers = {
        "Authorization": f"Bearer {token}",
        "X-Correlation-ID": correlation_id or "",
    }
    body = {"message": message, "hotel_id": hotel_id, "branch_id": branch_id}
    response = httpx.post(
        f"{settings.AI_SERVICE_URL.rstrip('/')}/ai/v1/generate",
        json=body,
        headers=headers,
        timeout=timeout,
    )
    response.raise_for_status()
    return response.json()
