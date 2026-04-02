from __future__ import annotations

from httpx import AsyncClient

from app.db.models import Video


async def test_update_progress(
    client: AsyncClient,
    auth_headers: dict[str, str],
    seed_video: Video,
) -> None:
    response = await client.post(
        f"/api/v1/progress/{seed_video.id}",
        headers=auth_headers,
        json={"watched_until": 120.5, "completed": False},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["video_id"] == seed_video.id
    assert data["watched_until"] == 120.5
    assert data["completed"] is False


async def test_progress_does_not_go_backwards(
    client: AsyncClient,
    auth_headers: dict[str, str],
    seed_video: Video,
) -> None:
    # First update to 200s
    await client.post(
        f"/api/v1/progress/{seed_video.id}",
        headers=auth_headers,
        json={"watched_until": 200.0, "completed": False},
    )
    # Try to go back to 100s
    response = await client.post(
        f"/api/v1/progress/{seed_video.id}",
        headers=auth_headers,
        json={"watched_until": 100.0, "completed": False},
    )
    assert response.status_code == 200
    assert response.json()["watched_until"] == 200.0  # stayed at max


async def test_progress_completed_stays_completed(
    client: AsyncClient,
    auth_headers: dict[str, str],
    seed_video: Video,
) -> None:
    # Mark completed
    await client.post(
        f"/api/v1/progress/{seed_video.id}",
        headers=auth_headers,
        json={"watched_until": 300.0, "completed": True},
    )
    # Update without completed flag
    response = await client.post(
        f"/api/v1/progress/{seed_video.id}",
        headers=auth_headers,
        json={"watched_until": 300.0, "completed": False},
    )
    assert response.status_code == 200
    assert response.json()["completed"] is True  # stays completed


async def test_progress_nonexistent_video(
    client: AsyncClient, auth_headers: dict[str, str]
) -> None:
    response = await client.post(
        "/api/v1/progress/99999",
        headers=auth_headers,
        json={"watched_until": 10.0},
    )
    assert response.status_code == 404
