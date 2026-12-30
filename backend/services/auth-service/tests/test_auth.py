from datetime import datetime, timezone
from types import SimpleNamespace
from uuid import uuid4

import pytest
from app import routes
from app.database import get_db
from app.main import app
from app.service import AuthenticationError, EmailAlreadyRegisteredError
from fastapi.testclient import TestClient


@pytest.fixture
def client():
    async def override_get_db():
        yield object()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def fake_user():
    return SimpleNamespace(
        id=uuid4(),
        email="test@example.com",
        is_active=True,
        created_at=datetime.now(timezone.utc),
    )


def test_register_success(client, fake_user, monkeypatch):
    async def mock_register_user(db, email, password):
        return fake_user

    monkeypatch.setattr(routes, "register_user", mock_register_user)

    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "password": "FinCore@Secure123",
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"
    assert "password_hash" not in response.json()


def test_register_duplicate_email(client, monkeypatch):
    async def mock_register_user(db, email, password):
        raise EmailAlreadyRegisteredError()

    monkeypatch.setattr(routes, "register_user", mock_register_user)

    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "password": "FinCore@Secure123",
        },
    )

    assert response.status_code == 409


def test_login_success(client, monkeypatch):
    async def mock_authenticate_user(db, email, password):
        return "sample-jwt-token"

    monkeypatch.setattr(routes, "authenticate_user", mock_authenticate_user)

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "test@example.com",
            "password": "FinCore@Secure123",
        },
    )

    assert response.status_code == 200
    assert response.json()["access_token"] == "sample-jwt-token"
    assert response.json()["token_type"] == "bearer"


def test_login_invalid_credentials(client, monkeypatch):
    async def mock_authenticate_user(db, email, password):
        raise AuthenticationError()

    monkeypatch.setattr(routes, "authenticate_user", mock_authenticate_user)

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "test@example.com",
            "password": "WrongPassword123",
        },
    )

    assert response.status_code == 401
    assert response.json()["error"]["message"] == "Invalid email or password."


def test_login_inactive_account(client, monkeypatch):
    async def mock_authenticate_user(db, email, password):
        raise AuthenticationError()

    monkeypatch.setattr(routes, "authenticate_user", mock_authenticate_user)

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "inactive@example.com",
            "password": "FinCore@Secure123",
        },
    )

    assert response.status_code == 401
