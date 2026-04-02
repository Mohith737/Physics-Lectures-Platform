from __future__ import annotations

from loguru import logger
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Course, Enrollment, Video


async def list_courses(db: AsyncSession, user_id: int) -> list[dict[str, object]]:
    result = await db.execute(
        select(
            Course,
            func.count(Video.id).label("video_count"),
        )
        .outerjoin(Video, Video.course_id == Course.id)
        .group_by(Course.id)
        .order_by(Course.id)
    )
    courses = result.all()

    enrollment_result = await db.execute(
        select(Enrollment.course_id).where(Enrollment.user_id == user_id)
    )
    enrolled_ids = {row[0] for row in enrollment_result.all()}

    logger.info("Listed {} courses for user_id={}", len(courses), user_id)
    return [
        {
            "id": course.id,
            "title": course.title,
            "description": course.description,
            "thumbnail_url": course.thumbnail_url,
            "video_count": video_count,
            "is_enrolled": course.id in enrolled_ids,
        }
        for course, video_count in courses
    ]


async def get_course(db: AsyncSession, course_id: int) -> dict[str, object] | None:
    result = await db.execute(
        select(
            Course,
            func.count(Video.id).label("video_count"),
        )
        .outerjoin(Video, Video.course_id == Course.id)
        .where(Course.id == course_id)
        .group_by(Course.id)
    )
    row = result.one_or_none()
    if row is None:
        return None
    course, video_count = row
    return {
        "id": course.id,
        "title": course.title,
        "description": course.description,
        "thumbnail_url": course.thumbnail_url,
        "video_count": video_count,
    }


async def create_course(
    db: AsyncSession, title: str, description: str | None, thumbnail_url: str | None
) -> Course:
    course = Course(title=title, description=description, thumbnail_url=thumbnail_url)
    db.add(course)
    await db.commit()
    await db.refresh(course)
    logger.info("Created course id={} title={}", course.id, course.title)
    return course


async def update_course(
    db: AsyncSession,
    course_id: int,
    title: str | None,
    description: str | None,
    thumbnail_url: str | None,
) -> Course | None:
    result = await db.execute(select(Course).where(Course.id == course_id))
    course = result.scalar_one_or_none()
    if course is None:
        return None
    if title is not None:
        course.title = title
    if description is not None:
        course.description = description
    if thumbnail_url is not None:
        course.thumbnail_url = thumbnail_url
    await db.commit()
    await db.refresh(course)
    logger.info("Updated course id={}", course.id)
    return course


async def delete_course(db: AsyncSession, course_id: int) -> bool:
    result = await db.execute(select(Course).where(Course.id == course_id))
    course = result.scalar_one_or_none()
    if course is None:
        return False
    await db.delete(course)
    await db.commit()
    logger.info("Deleted course id={}", course_id)
    return True
