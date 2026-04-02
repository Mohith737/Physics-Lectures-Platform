from __future__ import annotations

from app.auth.passwords import hash_password, verify_password


def test_hash_and_verify_correct_password() -> None:
    hashed = hash_password("mysecret")
    assert verify_password("mysecret", hashed)


def test_verify_wrong_password() -> None:
    hashed = hash_password("mysecret")
    assert not verify_password("wrongpassword", hashed)


def test_hash_produces_unique_outputs() -> None:
    h1 = hash_password("same")
    h2 = hash_password("same")
    assert h1 != h2  # bcrypt salts differ
    assert verify_password("same", h1)
    assert verify_password("same", h2)
