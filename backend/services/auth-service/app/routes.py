from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.schemas import TokenResponse, UserLogin, UserRegister, UserResponse
from app.service import (
    AuthenticationError,
    EmailAlreadyRegisteredError,
    authenticate_user,
    register_user,
)

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        409: {"description": "An account with this email already exists."},
    },
)
async def register(
    request: UserRegister,
    db: AsyncSession = Depends(get_db),
):
    """Register a new user account."""
    try:
        user = await register_user(
            db,
            request.email,
            request.password,
        )
        return user

    except EmailAlreadyRegisteredError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )


@router.post(
    "/login",
    response_model=TokenResponse,
    responses={
        401: {"description": "Invalid email or password."},
    },
)
async def login(
    request: UserLogin,
    db: AsyncSession = Depends(get_db),
):
    """Authenticate a user and issue an access token."""
    try:
        access_token = await authenticate_user(
            db,
            request.email,
            request.password,
        )
        return TokenResponse(access_token=access_token)

    except AuthenticationError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )


@router.get(
    "/me",
    response_model=UserResponse,
    responses={
        401: {"description": "Authentication required or invalid token."},
    },
)
async def get_me(
    current_user=Depends(get_current_user),
):
    """Return the currently authenticated user."""
    return current_user
