from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import db_session
from app.auth.deps import require_user
from app.core.config import get_settings
from app.db.models import User
from app.services.enrollments import is_enrolled
from app.services.videos import get_video_with_progress, list_videos_with_progress

router = APIRouter(prefix="/videos", tags=["videos"])


class VideoOut(BaseModel):
    id: int
    youtube_id: str
    title: str
    description: str | None
    duration: int
    order_index: int
    course_id: int
    transcript_file: str | None
    watched_until: float
    completed: bool


@router.get("", response_model=list[VideoOut])
async def list_videos(
    course_id: int | None = None,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> list[VideoOut]:
    if course_id is not None:
        enrolled = await is_enrolled(db, current_user.id, course_id)
        if not enrolled:
            raise HTTPException(status_code=403, detail="Not enrolled in this course")
    data = await list_videos_with_progress(db, current_user.id, course_id)
    return [VideoOut(**d) for d in data]


@router.get("/{video_id}", response_model=VideoOut)
async def get_video(
    video_id: int,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> VideoOut:
    data = await get_video_with_progress(db, video_id, current_user.id)
    if data is None:
        raise HTTPException(status_code=404, detail="Video not found")
    return VideoOut(**data)


@router.get("/{video_id}/transcript")
async def get_transcript(
    video_id: int,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> PlainTextResponse:
    data = await get_video_with_progress(db, video_id, current_user.id)
    if data is None:
        raise HTTPException(status_code=404, detail="Video not found")
    if not data["transcript_file"]:
        raise HTTPException(status_code=404, detail="No transcript available")

    settings = get_settings()
    transcript_path = Path(settings.transcripts_dir) / str(data["transcript_file"])
    if not transcript_path.is_file():
        raise HTTPException(status_code=404, detail="Transcript file not found")

    return PlainTextResponse(transcript_path.read_text(encoding="utf-8"))
