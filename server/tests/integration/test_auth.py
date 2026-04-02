from __future__ import annotations

from httpx import AsyncClient

from app.db.models import User


async def test_login_success(client: AsyncClient, seed_user: User) -> None:
    response = await client.post(
        "/auth/login",
        json={"username": "testuser", "password": "testpass"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert data["user"]["username"] == "testuser"
    assert data["user"]["email"] == "test@example.com"


async def test_login_wrong_password(client: AsyncClient, seed_user: User) -> None:
    response = await client.post(
        "/auth/login",
        json={"username": "testuser", "password": "wrongpass"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid credentials"


async def test_login_nonexistent_user(client: AsyncClient) -> None:
    response = await client.post(
        "/auth/login",
        json={"username": "nobody", "password": "whatever"},
    )
    assert response.status_code == 401


async def test_protected_route_without_token(client: AsyncClient) -> None:
    response = await client.get("/api/v1/courses")
    assert response.status_code == 401
