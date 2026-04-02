from __future__ import annotations

from loguru import logger
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Video, VideoProgress


async def list_videos_with_progress(
    db: AsyncSession, user_id: int, course_id: int | None = None
) -> list[dict[str, object]]:
    query = select(Video).order_by(Video.order_index)
    if course_id is not None:
        query = query.where(Video.course_id == course_id)

    videos_result = await db.execute(query)
    videos = videos_result.scalars().all()

    progress_result = await db.execute(
        select(VideoProgress).where(VideoProgress.user_id == user_id)
    )
    progress_map = {p.video_id: p for p in progress_result.scalars().all()}

    logger.info(
        "Listed {} videos for user_id={} course_id={}",
        len(videos),
        user_id,
        course_id,
    )
    return [
        {
            "id": v.id,
            "youtube_id": v.youtube_id,
            "title": v.title,
            "description": v.description,
            "duration": v.duration,
            "order_index": v.order_index,
            "course_id": v.course_id,
            "transcript_file": v.transcript_file,
            "watched_until": progress_map[v.id].watched_until if v.id in progress_map else 0.0,
            "completed": progress_map[v.id].completed if v.id in progress_map else False,
        }
        for v in videos
    ]


async def get_video_with_progress(
    db: AsyncSession, video_id: int, user_id: int
) -> dict[str, object] | None:
    result = await db.execute(select(Video).where(Video.id == video_id))
    video = result.scalar_one_or_none()
    if video is None:
        return None

    p_result = await db.execute(
        select(VideoProgress).where(
            VideoProgress.video_id == video_id,
            VideoProgress.user_id == user_id,
        )
    )
    p = p_result.scalar_one_or_none()

    logger.info("Fetched video id={} for user_id={}", video_id, user_id)
    return {
        "id": video.id,
        "youtube_id": video.youtube_id,
        "title": video.title,
        "description": video.description,
        "duration": video.duration,
        "order_index": video.order_index,
        "course_id": video.course_id,
        "transcript_file": video.transcript_file,
        "watched_until": p.watched_until if p else 0.0,
        "completed": p.completed if p else False,
    }
