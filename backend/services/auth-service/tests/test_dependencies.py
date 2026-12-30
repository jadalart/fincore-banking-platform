from datetime import datetime, timedelta, timezone

import jwt
import pytest
from app.config import settings
from app.dependencies import get_current_user
from fastapi import HTTPException


@pytest.mark.anyio
@pytest.mark.parametrize("token_type", ["invalid", "expired"])
async def test_reject_invalid_or_expired_token(token_type):
    if token_type == "invalid":
        token = "this-is-not-a-valid-jwt"
    else:
        now = datetime.now(timezone.utc)

        token = jwt.encode(
            {
                "sub": "00000000-0000-0000-0000-000000000001",
                "iat": now - timedelta(minutes=30),
                "exp": now - timedelta(minutes=15),
            },
            settings.jwt_secret_key.get_secret_value(),
            algorithm=settings.jwt_algorithm,
        )

    with pytest.raises(HTTPException) as exc_info:
        await get_current_user(token=token, db=None)

    assert exc_info.value.status_code == 401
