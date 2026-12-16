from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_admin_is_unavailable_without_server_key(monkeypatch):
    from app.routes import admin

    monkeypatch.setattr(admin, "get_settings", lambda: type("Settings", (), {"admin_api_key": ""})())
    response = client.get("/api/v1/admin/products")
    assert response.status_code == 503


def test_admin_rejects_missing_or_invalid_bearer(monkeypatch):
    from app.routes import admin

    monkeypatch.setattr(admin, "get_settings", lambda: type("Settings", (), {"admin_api_key": "test-secret"})())
    assert client.get("/api/v1/admin/products").status_code == 401
    assert client.get("/api/v1/admin/products", headers={"Authorization": "Bearer wrong"}).status_code == 401


def test_product_input_rejects_active_on_create(monkeypatch):
    from app.routes import admin

    monkeypatch.setattr(admin, "get_settings", lambda: type("Settings", (), {"admin_api_key": "test-secret"})())
    monkeypatch.setattr(admin, "SessionLocal", lambda: None)
    payload = {
        "sku": "TEST-1",
        "slug": "test-product",
        "title": "Test Product",
        "division": "EA DIGITAL",
        "price_amount": "9.99",
        "currency": "USD",
        "status": "active",
    }
    response = client.post("/api/v1/admin/products", json=payload, headers={"Authorization": "Bearer test-secret"})
    assert response.status_code == 422
