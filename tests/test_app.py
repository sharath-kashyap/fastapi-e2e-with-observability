from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "FastAPI Server Running"}


def test_get_users():
    response = client.get("/users")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_add_user():
    response = client.post("/users", json={"id": 4, "name": "Bob", "role": "Engineer"})
    assert response.status_code == 200
    assert response.json()["message"] == "User added"
