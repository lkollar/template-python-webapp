"""API endpoint tests."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_check(client: AsyncClient):
    """Test health check endpoint."""
    response = await client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_create_user(client: AsyncClient):
    """Test creating a user."""
    user_data = {
        "name": "John Doe",
        "email": "john@example.com",
    }
    response = await client.post("/api/users", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == user_data["name"]
    assert data["email"] == user_data["email"]
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_create_user_duplicate_email(client: AsyncClient):
    """Test creating a user with duplicate email fails."""
    user_data = {
        "name": "John Doe",
        "email": "john@example.com",
    }
    # Create first user
    response = await client.post("/api/users", json=user_data)
    assert response.status_code == 201

    # Try to create second user with same email
    response = await client.post("/api/users", json=user_data)
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"].lower()


@pytest.mark.asyncio
async def test_list_users(client: AsyncClient):
    """Test listing users."""
    # Create some users
    users = [
        {"name": "User 1", "email": "user1@example.com"},
        {"name": "User 2", "email": "user2@example.com"},
    ]
    for user_data in users:
        await client.post("/api/users", json=user_data)

    # List users
    response = await client.get("/api/users")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert all("id" in user for user in data)


@pytest.mark.asyncio
async def test_get_user(client: AsyncClient):
    """Test getting a specific user."""
    # Create a user
    user_data = {"name": "John Doe", "email": "john@example.com"}
    create_response = await client.post("/api/users", json=user_data)
    user_id = create_response.json()["id"]

    # Get the user
    response = await client.get(f"/api/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id
    assert data["name"] == user_data["name"]


@pytest.mark.asyncio
async def test_get_user_not_found(client: AsyncClient):
    """Test getting a non-existent user."""
    response = await client.get("/api/users/999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_update_user(client: AsyncClient):
    """Test updating a user."""
    # Create a user
    user_data = {"name": "John Doe", "email": "john@example.com"}
    create_response = await client.post("/api/users", json=user_data)
    user_id = create_response.json()["id"]

    # Update the user
    update_data = {"name": "Jane Doe"}
    response = await client.patch(f"/api/users/{user_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == update_data["name"]
    assert data["email"] == user_data["email"]  # Email unchanged


@pytest.mark.asyncio
async def test_update_user_not_found(client: AsyncClient):
    """Test updating a non-existent user."""
    update_data = {"name": "Jane Doe"}
    response = await client.patch("/api/users/999", json=update_data)
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_user(client: AsyncClient):
    """Test deleting a user."""
    # Create a user
    user_data = {"name": "John Doe", "email": "john@example.com"}
    create_response = await client.post("/api/users", json=user_data)
    user_id = create_response.json()["id"]

    # Delete the user
    response = await client.delete(f"/api/users/{user_id}")
    assert response.status_code == 204

    # Verify user is deleted
    response = await client.get(f"/api/users/{user_id}")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_user_not_found(client: AsyncClient):
    """Test deleting a non-existent user."""
    response = await client.delete("/api/users/999")
    assert response.status_code == 404
