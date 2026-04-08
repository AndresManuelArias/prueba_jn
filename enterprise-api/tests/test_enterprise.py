from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Enterprise API"}

def test_create_enterprise():
    enterprise_data = {
        "name": "Test Enterprise",
        "nit": 123456789,
        "gln": 987654321
    }
    response = client.post("/api/v1/enterprises/", json=enterprise_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == enterprise_data["name"]
    assert "id" in data

def test_read_enterprises():
    response = client.get("/api/v1/enterprises/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)