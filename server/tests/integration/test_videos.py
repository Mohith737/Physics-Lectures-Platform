from __future__ import annotations

from httpx import AsyncClient

from app.db.models import Course, Enrollment, Video


async def test_list_videos_enrolled(
    client: AsyncClient,
    auth_headers: dict[str, str],
    seed_video: Video,
    seed_enrollment: Enrollment,
    seed_course: Course,
) -> None:
    response = await client.get(f"/api/v1/videos?course_id={seed_course.id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert data[0]["title"] == "Test Video"
    assert data[0]["watched_until"] == 0.0
    assert data[0]["completed"] is False


async def test_list_videos_not_enrolled(
    client: AsyncClient,
    auth_headers: dict[str, str],
    seed_course: Course,
) -> None:
    response = await client.get(f"/api/v1/videos?course_id={seed_course.id}", headers=auth_headers)
    assert response.status_code == 403


async def test_get_single_video(
    client: AsyncClient,
    auth_headers: dict[str, str],
    seed_video: Video,
) -> None:
    response = await client.get(f"/api/v1/videos/{seed_video.id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["youtube_id"] == "test123"
    assert data["duration"] == 300


async def test_get_nonexistent_video(client: AsyncClient, auth_headers: dict[str, str]) -> None:
    response = await client.get("/api/v1/videos/99999", headers=auth_headers)
    assert response.status_code == 404
