import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from faker import Faker
from task_11.main_app import app, storage

fake = Faker()

@pytest_asyncio.fixture(autouse=True)
async def clear_storage():
    storage.clear()
    yield
    storage.clear()

@pytest_asyncio.fixture
async def async_client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client

@pytest.mark.asyncio
async def test_create_user_async(async_client):
    data = {"name": fake.name(), "age": fake.random_int(min=18, max=80)}
    response = await async_client.post("/users", json=data)
    assert response.status_code == 201
    assert "user_id" in response.json()
    assert response.json()["name"] == data["name"]

@pytest.mark.asyncio
async def test_get_existing_user(async_client):
    data = {"name": fake.name(), "age": 25}
    create_res = await async_client.post("/users", json=data)
    user_id = create_res.json()["user_id"]

    response = await async_client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["name"] == data["name"]

@pytest.mark.asyncio
async def test_get_nonexistent_user(async_client):
    response = await async_client.get("/users/9999")
    assert response.status_code == 404

@pytest.mark.asyncio
async def test_delete_existing_user(async_client):
    create_res = await async_client.post("/users", json={"name": fake.name(), "age": 30})
    user_id = create_res.json()["user_id"]

    response = await async_client.delete(f"/users/{user_id}")
    assert response.status_code == 204

@pytest.mark.asyncio
async def test_delete_nonexistent_user(async_client):
    response = await async_client.delete("/users/9999")
    assert response.status_code == 404