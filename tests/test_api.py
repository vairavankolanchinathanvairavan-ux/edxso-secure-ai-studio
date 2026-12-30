import os

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["api"] == "online"


def test_generate_rejects_missing_api_key():
    os.environ["API_KEY"] = "test-secret-key"

    response = client.post(
        "/api/generate",
        json={"prompt": "Test generation"},
    )

    assert response.status_code == 401


def test_generate_rejects_invalid_api_key():
    os.environ["API_KEY"] = "test-secret-key"

    response = client.post(
        "/api/generate",
        headers={"X-API-Key": "wrong-key"},
        json={"prompt": "Test generation"},
    )

    assert response.status_code == 401


def test_generate_rejects_short_prompt():
    os.environ["API_KEY"] = "test-secret-key"

    response = client.post(
        "/api/generate",
        headers={"X-API-Key": "test-secret-key"},
        json={"prompt": "a"},
    )

    assert response.status_code == 422
