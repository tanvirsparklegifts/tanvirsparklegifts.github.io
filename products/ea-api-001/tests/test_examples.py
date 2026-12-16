def test_echo_returns_validated_payload(client):
    response = client.post("/api/v1/examples/echo", json={"message": "hello"})
    assert response.status_code == 200
    assert response.json() == {"message": "hello", "length": 5}


def test_echo_rejects_empty_message(client):
    response = client.post("/api/v1/examples/echo", json={"message": ""})
    assert response.status_code == 422


def test_echo_rejects_oversized_message(client):
    response = client.post("/api/v1/examples/echo", json={"message": "x" * 2001})
    assert response.status_code == 422
