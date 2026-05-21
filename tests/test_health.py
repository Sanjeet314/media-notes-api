from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "media-notes-api"


def test_version_returns_app_version() -> None:
    response = client.get("/version")

    assert response.status_code == 200
    assert response.json()["app_version"] == "0.2.0"
