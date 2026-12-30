from datetime import datetime, timezone
from types import SimpleNamespace
from uuid import uuid4

from app.dependencies import get_current_user
from app.main import app
from fastapi.testclient import TestClient


def test_get_me_authenticated_user():
    user = SimpleNamespace(
        id=uuid4(),
        email="test@example.com",
        is_active=True,
        created_at=datetime.now(timezone.utc),
    )

    async def override_get_current_user():
        return user

    app.dependency_overrides[get_current_user] = override_get_current_user

    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/auth/me")

        assert response.status_code == 200
        assert response.json()["email"] == "test@example.com"
        assert response.json()["is_active"] is True
        assert "password_hash" not in response.json()

    finally:
        app.dependency_overrides.clear()


def test_get_me_without_token():
    with TestClient(app) as client:
        response = client.get("/api/v1/auth/me")

    assert response.status_code == 401
