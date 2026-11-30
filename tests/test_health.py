from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_and_items() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

    create_resp = client.post("/items", json={"title": "Mechanical Keyboard", "price": 120.0})
    assert create_resp.status_code == 201
    assert create_resp.json()["title"] == "Mechanical Keyboard"

    list_resp = client.get("/items")
    assert list_resp.status_code == 200
    assert len(list_resp.json()) >= 1
