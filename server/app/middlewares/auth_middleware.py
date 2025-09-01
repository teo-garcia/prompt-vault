"""
Authentication middleware and dependencies.

This module provides FastAPI dependencies for authentication and authorization.
It handles JWT token extraction, validation, and user retrieval.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlmodel import Session

from ..models.user import User
from ..services.auth_service import AuthService
from ..utils.database import get_session

# OAuth2 scheme for token-based authentication
# This tells FastAPI where to look for the token (Authorization header)
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="auth/login",  # URL where clients can get tokens
    scheme_name="JWT",  # Name of the security scheme
)


async def get_current_user(
    token: str = Depends(oauth2_scheme), session: Session = Depends(get_session)
) -> User:
    """
    FastAPI dependency to get the current authenticated user.

    This function:
    1. Extracts the JWT token from the Authorization header
    2. Validates the token and extracts user information
    3. Looks up the user in the database
    4. Returns the user object

    Args:
        token: JWT token from Authorization header
        session: Database session

    Returns:
        Current authenticated user

    Raises:
        HTTPException: If token is invalid or user not found

    Usage in FastAPI routes:
        @app.get("/protected")
        async def protected_route(current_user: User = Depends(get_current_user)):
            return {"message": f"Hello {current_user.email}"}
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    # Create auth service and get user from token
    auth_service = AuthService(session)
    user = auth_service.get_current_user_from_token(token)

    if user is None:
        raise credentials_exception

    return user


async def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """
    FastAPI dependency to get the current active user.

    This adds an additional check to ensure the user account is active.
    Useful for routes that require an active account.

    Args:
        current_user: Current user from get_current_user dependency

    Returns:
        Current active user

    Raises:
        HTTPException: If user account is disabled
    """
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Inactive user account"
        )
    return current_user


def get_auth_service(session: Session = Depends(get_session)) -> AuthService:
    """
    FastAPI dependency to get an AuthService instance.

    This provides a convenient way to inject the auth service
    into controller functions.

    Args:
        session: Database session

    Returns:
        AuthService instance
    """
    return AuthService(session)
