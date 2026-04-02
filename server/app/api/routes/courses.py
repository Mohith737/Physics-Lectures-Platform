from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import db_session
from app.auth.deps import require_user
from app.db.models import User
from app.services.courses import (
    create_course,
    delete_course,
    get_course,
    list_courses,
    update_course,
)

router = APIRouter(prefix="/courses", tags=["courses"])


class CourseOut(BaseModel):
    id: int
    title: str
    description: str | None
    thumbnail_url: str | None
    video_count: int
    is_enrolled: bool = False


class CourseCreate(BaseModel):
    title: str
    description: str | None = None
    thumbnail_url: str | None = None


class CourseUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    thumbnail_url: str | None = None


@router.get("", response_model=list[CourseOut])
async def list_all_courses(
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> list[CourseOut]:
    data = await list_courses(db, current_user.id)
    return [CourseOut(**d) for d in data]


@router.get("/{course_id}", response_model=CourseOut)
async def get_single_course(
    course_id: int,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> CourseOut:
    data = await get_course(db, course_id)
    if data is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return CourseOut(**data)


@router.post("", response_model=CourseOut, status_code=201)
async def create_new_course(
    body: CourseCreate,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> CourseOut:
    course = await create_course(db, body.title, body.description, body.thumbnail_url)
    return CourseOut(
        id=course.id,
        title=course.title,
        description=course.description,
        thumbnail_url=course.thumbnail_url,
        video_count=0,
        is_enrolled=False,
    )


@router.put("/{course_id}", response_model=CourseOut)
async def update_existing_course(
    course_id: int,
    body: CourseUpdate,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> CourseOut:
    course = await update_course(db, course_id, body.title, body.description, body.thumbnail_url)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    data = await get_course(db, course_id)
    if data is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return CourseOut(**data)


@router.delete("/{course_id}", status_code=204)
async def delete_existing_course(
    course_id: int,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> None:
    deleted = await delete_course(db, course_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Course not found")
