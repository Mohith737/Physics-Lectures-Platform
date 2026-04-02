from __future__ import annotations

from datetime import UTC, datetime, timedelta

import jwt
from loguru import logger
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.passwords import verify_password
from app.core.config import get_settings
from app.db.models import User


def _make_token(user_id: int) -> str:
    settings = get_settings()
    payload = {
        "sub": str(user_id),
        "exp": datetime.now(UTC) + timedelta(days=7),
    }
    return jwt.encode(payload, settings.secret_key, algorithm="HS256")


async def login(db: AsyncSession, username: str, password: str) -> tuple[str, User]:
    result = await db.execute(select(User).where(User.username == username))
    user = result.scalar_one_or_none()
    if user is None or not verify_password(password, user.password_hash):
        logger.warning("Failed login attempt for username={}", username)
        return "", None  # type: ignore[return-value]
    logger.info("User logged in: id={} username={}", user.id, user.username)
    return _make_token(user.id), user
