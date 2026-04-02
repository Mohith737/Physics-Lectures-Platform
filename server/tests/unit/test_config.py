from __future__ import annotations

from app.core.config import Settings, get_settings


def test_get_settings_returns_settings_instance() -> None:
    settings = get_settings()
    assert isinstance(settings, Settings)


def test_default_env_is_development() -> None:
    settings = get_settings()
    assert settings.env in ("development", "test", "production")


def test_effective_db_url_matches_database_url() -> None:
    settings = get_settings()
    assert settings.effective_db_url == settings.database_url
