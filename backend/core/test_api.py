from django.test import Client
from django.urls import reverse

import pytest


def test_liveness_endpoint_returns_ok():
    response = Client().get("/api/v1/health/live")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "core-api"


def test_correlation_id_is_generated_and_returned():
    response = Client().get("/api/v1/health/live")
    assert response.status_code == 200
    request_id = response["X-Correlation-ID"]
    assert len(request_id) >= 8


def test_invalid_correlation_id_is_replaced():
    response = Client().get(
        "/api/v1/health/live",
        headers={"X-Correlation-ID": "bad id with spaces"},
    )
    assert response.status_code == 200
    assert response["X-Correlation-ID"] != "bad id with spaces"


@pytest.mark.django_db
def test_openapi_schema_is_generated():
    response = Client().get("/api/v1/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert "/api/v1/health/live" in schema["paths"]
