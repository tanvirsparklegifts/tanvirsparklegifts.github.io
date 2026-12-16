from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_identifies_store_api():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["service"] == "ELITEAXIS GLOBAL Store API"


def test_health_is_live_without_database():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readiness_fails_closed_without_database(monkeypatch):
    import app.main as main

    monkeypatch.setattr(main, "check_database", lambda: False)
    response = client.get("/ready")
    assert response.status_code == 503
