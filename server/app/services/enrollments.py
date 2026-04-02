from __future__ import annotations

from loguru import logger
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Course, Enrollment


async def enroll_user(db: AsyncSession, user_id: int, course_id: int) -> Enrollment:
    result = await db.execute(
        select(Enrollment).where(
            Enrollment.user_id == user_id,
            Enrollment.course_id == course_id,
        )
    )
    existing = result.scalar_one_or_none()
    if existing:
        logger.info("User {} already enrolled in course {}", user_id, course_id)
        return existing

    enrollment = Enrollment(user_id=user_id, course_id=course_id)
    db.add(enrollment)
    await db.commit()
    await db.refresh(enrollment)
    logger.info("Enrolled user {} in course {}", user_id, course_id)
    return enrollment


async def unenroll_user(db: AsyncSession, user_id: int, course_id: int) -> bool:
    result = await db.execute(
        select(Enrollment).where(
            Enrollment.user_id == user_id,
            Enrollment.course_id == course_id,
        )
    )
    enrollment = result.scalar_one_or_none()
    if enrollment is None:
        return False
    await db.delete(enrollment)
    await db.commit()
    logger.info("Unenrolled user {} from course {}", user_id, course_id)
    return True


async def get_user_enrollments(db: AsyncSession, user_id: int) -> list[dict[str, object]]:
    result = await db.execute(
        select(Enrollment, Course)
        .join(Course, Course.id == Enrollment.course_id)
        .where(Enrollment.user_id == user_id)
        .order_by(Enrollment.enrolled_at)
    )
    rows = result.all()
    logger.info("Fetched {} enrollments for user {}", len(rows), user_id)
    return [
        {
            "id": enrollment.id,
            "course_id": course.id,
            "course_title": course.title,
            "enrolled_at": enrollment.enrolled_at.isoformat(),
        }
        for enrollment, course in rows
    ]


async def is_enrolled(db: AsyncSession, user_id: int, course_id: int) -> bool:
    result = await db.execute(
        select(Enrollment).where(
            Enrollment.user_id == user_id,
            Enrollment.course_id == course_id,
        )
    )
    return result.scalar_one_or_none() is not None
