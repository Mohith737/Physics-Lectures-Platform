from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Resource


async def list_resources(db: AsyncSession) -> list[Resource]:
    result = await db.execute(select(Resource))
    return list(result.scalars().all())
