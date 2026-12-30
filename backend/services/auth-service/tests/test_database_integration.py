import uuid

import pytest
from app.database import AsyncSessionLocal, engine
from app.models import User
from app.service import EmailAlreadyRegisteredError, register_user
from sqlalchemy import delete


@pytest.mark.anyio
async def test_duplicate_email_database_conflict(monkeypatch):
    email = f"race-{uuid.uuid4().hex}@example.com"
    password = "FinCore@Test12345"

    async def simulate_concurrent_lookup(db, email):
        return None

    monkeypatch.setattr(
        "app.service.repository.get_user_by_email",
        simulate_concurrent_lookup,
    )

    try:
        async with AsyncSessionLocal() as db:
            await register_user(db, email, password)

            with pytest.raises(EmailAlreadyRegisteredError):
                await register_user(db, email, password)

    finally:
        async with AsyncSessionLocal() as db:
            await db.execute(delete(User).where(User.email == email))
            await db.commit()

        await engine.dispose()
