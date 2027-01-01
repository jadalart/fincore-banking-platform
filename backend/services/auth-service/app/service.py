from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app import repository
from app.jwt_tokens import create_access_token
from app.models import User
from app.security import hash_password, verify_password


class AuthenticationError(Exception):
    """Raised when authentication fails."""


class EmailAlreadyRegisteredError(Exception):
    """Raised when an email address is already registered."""


async def register_user(
    db: AsyncSession,
    email: str,
    password: str,
) -> User:
    """Register a new user with a securely hashed password."""
    normalized_email = email.strip().lower()

    existing_user = await repository.get_user_by_email(
        db,
        normalized_email,
    )

    if existing_user:
        raise EmailAlreadyRegisteredError("An account with this email already exists.")

    hashed_password = hash_password(password)

    try:
        return await repository.create_user(
            db,
            normalized_email,
            hashed_password,
        )
    except IntegrityError as exc:
        if getattr(exc.orig, "sqlstate", None) == "23505":
            raise EmailAlreadyRegisteredError("An account with this email already exists.") from exc
        raise


async def authenticate_user(
    db: AsyncSession,
    email: str,
    password: str,
) -> str:
    """Authenticate a user and return an access token."""
    normalized_email = email.strip().lower()

    user = await repository.get_user_by_email(
        db,
        normalized_email,
    )

    if not user or not verify_password(password, user.password_hash):
        raise AuthenticationError("Invalid email or password.")

    if not user.is_active:
        raise AuthenticationError("Invalid email or password.")

    return create_access_token(str(user.id))
