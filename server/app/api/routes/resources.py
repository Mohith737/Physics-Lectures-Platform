from __future__ import annotations

import os

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import db_session
from app.auth.deps import require_user
from app.core.config import get_settings
from app.db.models import Resource, User
from app.services.resources import list_resources

router = APIRouter(prefix="/resources", tags=["resources"])


class ResourceOut(BaseModel):
    id: int
    title: str
    filename: str
    description: str | None
    file_type: str
    video_id: int | None

    model_config = {"from_attributes": True}


@router.get("", response_model=list[ResourceOut])
async def get_resources(
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> list[ResourceOut]:
    resources = await list_resources(db)
    return [ResourceOut.model_validate(r) for r in resources]


@router.get("/download/{resource_id}")
async def download_resource(
    resource_id: int,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> FileResponse:
    result = await db.execute(select(Resource).where(Resource.id == resource_id))
    resource = result.scalar_one_or_none()
    if resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")

    settings = get_settings()
    file_path = os.path.join(settings.resources_dir, resource.filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not on server")

    return FileResponse(path=file_path, filename=resource.filename, media_type="application/pdf")
