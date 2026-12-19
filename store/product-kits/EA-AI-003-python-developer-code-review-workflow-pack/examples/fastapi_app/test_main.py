from fastapi.testclient import TestClient
from main import app, _items

client = TestClient(app)

def setup_function():
    _items.clear()

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_and_read_item():
    created = client.post("/items", json={"name": "Sample", "quantity": 3})
    assert created.status_code == 201
    item_id = created.json()["id"]
    fetched = client.get(f"/items/{item_id}")
    assert fetched.status_code == 200
    assert fetched.json()["name"] == "Sample"

def test_reject_invalid_quantity():
    response = client.post("/items", json={"name": "Sample", "quantity": 0})
    assert response.status_code == 422

def test_missing_item():
    response = client.get("/items/999")
    assert response.status_code == 404
