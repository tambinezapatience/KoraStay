from django.test import Client


def test_liveness_endpoint_returns_ok():
    response = Client().get("/api/v1/health/live")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "core-api"
