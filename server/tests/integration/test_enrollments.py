from __future__ import annotations

from httpx import AsyncClient

from app.db.models import Course, Enrollment


async def test_enroll_in_course(
    client: AsyncClient, auth_headers: dict[str, str], seed_course: Course
) -> None:
    response = await client.post(f"/api/v1/enrollments/{seed_course.id}", headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["course_id"] == seed_course.id
    assert data["course_title"] == "Test Course"


async def test_enroll_in_nonexistent_course(
    client: AsyncClient, auth_headers: dict[str, str]
) -> None:
    response = await client.post("/api/v1/enrollments/99999", headers=auth_headers)
    assert response.status_code == 404


async def test_list_enrollments(
    client: AsyncClient,
    auth_headers: dict[str, str],
    seed_enrollment: Enrollment,
) -> None:
    response = await client.get("/api/v1/enrollments", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert data[0]["course_title"] == "Test Course"


async def test_unenroll(
    client: AsyncClient,
    auth_headers: dict[str, str],
    seed_enrollment: Enrollment,
    seed_course: Course,
) -> None:
    response = await client.delete(f"/api/v1/enrollments/{seed_course.id}", headers=auth_headers)
    assert response.status_code == 204


async def test_unenroll_not_enrolled(
    client: AsyncClient, auth_headers: dict[str, str], seed_course: Course
) -> None:
    response = await client.delete(f"/api/v1/enrollments/{seed_course.id}", headers=auth_headers)
    assert response.status_code == 404
