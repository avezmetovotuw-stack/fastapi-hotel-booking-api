from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_room():
    payload = {
        "number": "TEST-101",
        "room_type": "Standard",
        "price_per_night": 250000,
        "capacity": 2,
        "is_available": True,
    }
    response = client.post("/api/v1/rooms/", json=payload)
    assert response.status_code in (201, 400)
