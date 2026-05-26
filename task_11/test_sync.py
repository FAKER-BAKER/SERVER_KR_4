from fastapi.testclient import TestClient
from task_11.main_app import app, storage
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_storage():
    storage.clear()
    yield
    storage.clear()

def test_create_user():
    response = client.post("/users", json={"name": "Alice", "age": 25})
    assert response.status_code == 201
    assert response.json()["name"] == "Alice"
    assert "user_id" in response.json()

def test_get_user():
    post_res = client.post("/users", json={"name": "Bob", "age": 30})
    user_id = post_res.json()["user_id"]
    
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Bob"

def test_delete_user():
    post_res = client.post("/users", json={"name": "Charlie", "age": 35})
    user_id = post_res.json()["user_id"]
    
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 204
    
    check_res = client.get(f"/users/{user_id}")
    assert check_res.status_code == 404