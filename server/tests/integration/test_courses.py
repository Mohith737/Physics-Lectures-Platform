from __future__ import annotations

from httpx import AsyncClient

from app.db.models import Course


async def test_list_courses(
    client: AsyncClient, auth_headers: dict[str, str], seed_course: Course
) -> None:
    response = await client.get("/api/v1/courses", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    titles = [c["title"] for c in data]
    assert "Test Course" in titles


async def test_get_course(
    client: AsyncClient, auth_headers: dict[str, str], seed_course: Course
) -> None:
    response = await client.get(f"/api/v1/courses/{seed_course.id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Course"
    assert data["video_count"] == 0


async def test_get_nonexistent_course(client: AsyncClient, auth_headers: dict[str, str]) -> None:
    response = await client.get("/api/v1/courses/99999", headers=auth_headers)
    assert response.status_code == 404


async def test_create_course(client: AsyncClient, auth_headers: dict[str, str]) -> None:
    response = await client.post(
        "/api/v1/courses",
        headers=auth_headers,
        json={"title": "New Course", "description": "Brand new"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "New Course"
    assert data["description"] == "Brand new"
    assert data["video_count"] == 0


async def test_update_course(
    client: AsyncClient, auth_headers: dict[str, str], seed_course: Course
) -> None:
    response = await client.put(
        f"/api/v1/courses/{seed_course.id}",
        headers=auth_headers,
        json={"title": "Updated Title"},
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"


async def test_delete_course(
    client: AsyncClient, auth_headers: dict[str, str], seed_course: Course
) -> None:
    response = await client.delete(f"/api/v1/courses/{seed_course.id}", headers=auth_headers)
    assert response.status_code == 204

    response = await client.get(f"/api/v1/courses/{seed_course.id}", headers=auth_headers)
    assert response.status_code == 404
