from fastapi.testclient import TestClient

from app.main import app


def test_health_and_items() -> None:
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

        created = client.post("/items", json={"title": "Mechanical Keyboard", "price": 120.0})
        assert created.status_code == 201
        item_id = created.json()["id"]

        listed = client.get("/items")
        assert listed.status_code == 200
        assert any(item["id"] == item_id for item in listed.json())

        assert client.delete(f"/items/{item_id}").status_code == 204
        assert client.delete(f"/items/{item_id}").status_code == 404
