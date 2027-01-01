from fastapi.testclient import TestClient

from app.main import app
import jwt
import time

from app.config import settings

client = TestClient(app)


def test_liveness_endpoint_returns_ok():
    response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "ai-service"


def test_readiness_is_not_always_success(monkeypatch):
    settings.ai_service_require_django = True
    settings.django_internal_url = "http://unavailable.invalid"
    response = client.get("/health/ready")
    assert response.status_code == 503
    assert response.json()["status"] == "not_ready"


def test_internal_auth_rejects_missing_credentials():
    response = client.post("/ai/v1/generate", json={"message": "hello"})
    assert response.status_code == 401


def test_internal_auth_rejects_expired_credentials(monkeypatch):
    monkeypatch.setattr(settings, "internal_service_token_secret", "test-secret")
    monkeypatch.setattr(settings, "internal_service_issuer", "korastay-django")
    monkeypatch.setattr(settings, "internal_service_audience", "korastay-ai")
    now = int(time.time())
    token = jwt.encode(
        {"iss": "korastay-django", "aud": "korastay-ai", "sub": "django-core",
         "iat": now - 120, "exp": now - 60},
        "test-secret",
        algorithm="HS256",
    )
    response = client.post(
        "/ai/v1/generate",
        json={"message": "hello"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 401


def test_internal_auth_accepts_valid_credentials(monkeypatch):
    monkeypatch.setattr(settings, "internal_service_token_secret", "test-secret")
    monkeypatch.setattr(settings, "internal_service_issuer", "korastay-django")
    monkeypatch.setattr(settings, "internal_service_audience", "korastay-ai")
    now = int(time.time())
    token = jwt.encode(
        {"iss": "korastay-django", "aud": "korastay-ai", "sub": "django-core",
         "iat": now, "exp": now + 60},
        "test-secret",
        algorithm="HS256",
    )
    response = client.post(
        "/ai/v1/generate",
        json={"message": "hello", "provider": "gemini", "model": settings.gemini_default_model},
        headers={"Authorization": f"Bearer {token}", "X-Correlation-ID": "valid-request-123"},
    )
    assert response.status_code in (200, 502)
