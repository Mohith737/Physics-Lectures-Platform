from __future__ import annotations

from loguru import logger
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import VideoProgress


async def upsert_progress(
    db: AsyncSession,
    user_id: int,
    video_id: int,
    watched_until: float,
    completed: bool,
) -> VideoProgress:
    result = await db.execute(
        select(VideoProgress).where(
            VideoProgress.user_id == user_id,
            VideoProgress.video_id == video_id,
        )
    )
    progress = result.scalar_one_or_none()

    if progress:
        if watched_until > progress.watched_until:
            progress.watched_until = watched_until
        progress.completed = completed or progress.completed
    else:
        progress = VideoProgress(
            user_id=user_id,
            video_id=video_id,
            watched_until=watched_until,
            completed=completed,
        )
        db.add(progress)

    await db.commit()
    await db.refresh(progress)
    logger.info(
        "Progress updated: user={} video={} watched_until={:.1f} completed={}",
        user_id,
        video_id,
        progress.watched_until,
        progress.completed,
    )
    return progress
