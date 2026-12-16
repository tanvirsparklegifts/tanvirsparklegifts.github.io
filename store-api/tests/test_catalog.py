from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_catalog_requires_database(monkeypatch):
    import app.routes.catalog as catalog

    monkeypatch.setattr(catalog, "SessionLocal", None)
    response = client.get("/api/v1/catalog")
    assert response.status_code == 503
    assert response.json()["detail"] == "Catalogue database is not connected"


def test_catalog_pagination_is_bounded():
    response = client.get("/api/v1/catalog?limit=101")
    assert response.status_code == 422
