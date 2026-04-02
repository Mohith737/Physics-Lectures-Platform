from __future__ import annotations

from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import db_session
from app.auth.deps import require_user
from app.db.models import User, Video
from app.services.progress import upsert_progress

router = APIRouter(prefix="/progress", tags=["progress"])


class ProgressUpdate(BaseModel):
    watched_until: float
    completed: bool = False


class ProgressOut(BaseModel):
    video_id: int
    watched_until: float
    completed: bool
    updated_at: datetime

    model_config = {"from_attributes": True}


@router.post("/{video_id}", response_model=ProgressOut)
async def update_progress(
    video_id: int,
    body: ProgressUpdate,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> ProgressOut:
    result = await db.execute(select(Video).where(Video.id == video_id))
    if result.scalar_one_or_none() is None:
        raise HTTPException(status_code=404, detail="Video not found")

    progress = await upsert_progress(
        db, current_user.id, video_id, body.watched_until, body.completed
    )
    return ProgressOut.model_validate(progress)
