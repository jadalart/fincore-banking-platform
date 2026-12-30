import uuid

import pytest
from app.database import AsyncSessionLocal, engine
from app.dependencies import get_current_user
from app.models import User
from app.service import authenticate_user, register_user
from sqlalchemy import delete


@pytest.mark.anyio
async def test_complete_database_authentication_flow():
    email = f"jwt-{uuid.uuid4().hex}@example.com"
    password = "FinCore@Test12345"

    try:
        async with AsyncSessionLocal() as db:
            # Register user in PostgreSQL.
            registered_user = await register_user(db, email, password)

            # Authenticate and generate a real JWT.
            access_token = await authenticate_user(db, email, password)

            assert access_token
            assert isinstance(access_token, str)

            # Validate JWT and retrieve user from PostgreSQL.
            current_user = await get_current_user(
                token=access_token,
                db=db,
            )

            assert current_user.id == registered_user.id
            assert current_user.email == email
            assert current_user.is_active is True

    finally:
        # Remove only this test's temporary user.
        async with AsyncSessionLocal() as db:
            await db.execute(delete(User).where(User.email == email))
            await db.commit()

        await engine.dispose()
