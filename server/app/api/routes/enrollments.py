from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import db_session
from app.auth.deps import require_user
from app.db.models import User
from app.services.courses import get_course
from app.services.enrollments import enroll_user, get_user_enrollments, unenroll_user

router = APIRouter(prefix="/enrollments", tags=["enrollments"])


class EnrollmentOut(BaseModel):
    id: int
    course_id: int
    course_title: str
    enrolled_at: str


@router.get("", response_model=list[EnrollmentOut])
async def list_enrollments(
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> list[EnrollmentOut]:
    data = await get_user_enrollments(db, current_user.id)
    return [EnrollmentOut(**d) for d in data]


@router.post("/{course_id}", response_model=EnrollmentOut, status_code=201)
async def enroll(
    course_id: int,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> EnrollmentOut:
    course = await get_course(db, course_id)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    enrollment = await enroll_user(db, current_user.id, course_id)
    return EnrollmentOut(
        id=enrollment.id,
        course_id=course_id,
        course_title=course["title"],
        enrolled_at=enrollment.enrolled_at.isoformat(),
    )


@router.delete("/{course_id}", status_code=204)
async def unenroll(
    course_id: int,
    db: AsyncSession = Depends(db_session),
    current_user: User = Depends(require_user),
) -> None:
    removed = await unenroll_user(db, current_user.id, course_id)
    if not removed:
        raise HTTPException(status_code=404, detail="Enrollment not found")
