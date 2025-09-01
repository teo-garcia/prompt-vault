"""
Authentication-related Pydantic schemas.

These schemas define the structure of requests and responses for authentication
endpoints. They provide validation and documentation for the API.
"""

from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class UserCreateRequest(BaseModel):
    """
    Schema for user registration requests.

    This is what clients send when creating a new user account.
    """

    email: EmailStr = Field(
        description="Valid email address", example="user@example.com"
    )
    password: str = Field(
        min_length=8,
        max_length=100,
        description="Password (minimum 8 characters)",
        example="securepassword123",
    )
    full_name: str | None = Field(
        default=None, max_length=255, description="User's full name", example="John Doe"
    )


class UserResponse(BaseModel):
    """
    Schema for user data in API responses.

    This is what gets returned to clients (excludes sensitive data).
    """

    id: int = Field(description="Unique user identifier")
    email: str = Field(description="User's email address")
    full_name: str | None = Field(description="User's full name")
    is_active: bool = Field(description="Whether the account is active")
    created_at: datetime = Field(description="When the account was created")

    class Config:
        from_attributes = True  # Allow creation from SQLModel objects


class LoginRequest(BaseModel):
    """
    Schema for login requests.

    Alternative to OAuth2PasswordRequestForm for JSON-based login.
    """

    email: EmailStr = Field(
        description="User's email address", example="user@example.com"
    )
    password: str = Field(description="User's password", example="securepassword123")


class TokenResponse(BaseModel):
    """
    Schema for authentication token responses.

    This is returned after successful login.
    """

    access_token: str = Field(
        description="JWT access token",
        example="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    )
    token_type: str = Field(
        default="bearer", description="Token type (always 'bearer')"
    )
    expires_in: int = Field(
        description="Token expiration time in seconds", example=86400
    )


class TokenData(BaseModel):
    """
    Schema for JWT token payload data.

    This represents the data stored inside JWT tokens.
    """

    sub: str | None = Field(default=None, description="Subject (user email)")
    exp: datetime | None = Field(default=None, description="Expiration time")


class ErrorResponse(BaseModel):
    """
    Schema for error responses.

    Standardized error format for all API endpoints.
    """

    detail: str = Field(description="Error message", example="Invalid credentials")
    error_code: str | None = Field(
        default=None,
        description="Machine-readable error code",
        example="INVALID_CREDENTIALS",
    )
