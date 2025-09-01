"""
JWT token creation and validation utilities.

This module handles JSON Web Token operations for authentication.
"""

from datetime import datetime, timedelta
from typing import Any

from jose import JWTError, jwt

from ..config import settings


def create_access_token(
    data: dict[str, Any], expires_delta: timedelta | None = None
) -> str:
    """
    Create a JWT access token.

    Args:
        data: The payload data to encode in the token (usually user identifier)
        expires_delta: Optional custom expiration time

    Returns:
        The encoded JWT token as a string

    Example:
        >>> token = create_access_token({"sub": "user@example.com"})
        >>> print(token)
        eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
    """
    to_encode = data.copy()

    # Set expiration time
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(hours=settings.jwt_expire_hours)

    # Add expiration and issued-at claims to the token
    to_encode.update({"exp": expire, "iat": datetime.utcnow()})

    # Encode the token using our secret key
    encoded_jwt = jwt.encode(
        to_encode, settings.jwt_secret, algorithm=settings.jwt_algorithm
    )
    return encoded_jwt


def decode_access_token(token: str) -> dict[str, Any] | None:
    """
    Decode and validate a JWT access token.

    Args:
        token: The JWT token to decode

    Returns:
        The decoded payload if valid, None if invalid

    Example:
        >>> payload = decode_access_token(token)
        >>> if payload:
        ...     user_email = payload.get("sub")
    """
    try:
        payload = jwt.decode(
            token, settings.jwt_secret, algorithms=[settings.jwt_algorithm]
        )
        return payload
    except JWTError:
        return None


def get_token_expiration_time() -> int:
    """
    Get token expiration time in seconds.

    Returns:
        Token expiration time in seconds
    """
    return settings.jwt_expire_hours * 3600  # Convert hours to seconds
