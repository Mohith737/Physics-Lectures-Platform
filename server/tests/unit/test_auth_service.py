from __future__ import annotations

from datetime import UTC, datetime

import jwt

from app.core.config import get_settings
from app.services.auth import _make_token


def test_make_token_contains_sub() -> None:
    token = _make_token(42)
    settings = get_settings()
    payload = jwt.decode(token, settings.secret_key, algorithms=["HS256"])
    assert payload["sub"] == "42"
    assert "exp" in payload


def test_make_token_expiry_is_in_future() -> None:
    token = _make_token(1)
    settings = get_settings()
    payload = jwt.decode(token, settings.secret_key, algorithms=["HS256"])
    exp = datetime.fromtimestamp(payload["exp"], tz=UTC)
    assert exp > datetime.now(UTC)


def test_make_token_different_users_produce_different_tokens() -> None:
    t1 = _make_token(1)
    t2 = _make_token(2)
    assert t1 != t2
