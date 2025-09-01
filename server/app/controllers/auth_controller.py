"""
Authentication controller.

This module contains the FastAPI route handlers for authentication endpoints.
Controllers are responsible for handling HTTP requests, calling services,
and returning appropriate responses.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from ..middlewares.auth_middleware import get_auth_service, get_current_active_user
from ..models.user import User
from ..schemas.auth_schemas import (
    LoginRequest,
    TokenResponse,
    UserCreateRequest,
    UserResponse,
)
from ..services.auth_service import AuthService

# Create router for authentication endpoints
router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/signup",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Create a new user account with email and password",
)
async def signup(
    user_data: UserCreateRequest, auth_service: AuthService = Depends(get_auth_service)
) -> UserResponse:
    """
    Register a new user.

    Creates a new user account with the provided email and password.
    The password is automatically hashed using bcrypt before storage.

    Args:
        user_data: User registration data (email, password, full_name)
        auth_service: Authentication service dependency

    Returns:
        UserResponse: The created user (without sensitive data)

    Raises:
        HTTPException 400: If email is already registered
    """
    try:
        user = auth_service.create_user(user_data)
        return user
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Login with email and password",
    description="Authenticate user and return JWT access token",
)
async def login_with_form(
    form_data: OAuth2PasswordRequestForm = Depends(),
    auth_service: AuthService = Depends(get_auth_service),
) -> TokenResponse:
    """
    Login using OAuth2 password flow (form data).

    This endpoint accepts form-encoded data (username and password).
    The username field should contain the user's email address.

    Args:
        form_data: OAuth2 form with username (email) and password
        auth_service: Authentication service dependency

    Returns:
        TokenResponse: Access token and metadata

    Raises:
        HTTPException 401: If credentials are invalid
    """
    # Authenticate user (form_data.username is actually the email)
    user = auth_service.authenticate_user(
        email=form_data.username,  # OAuth2 form uses 'username' field for email
        password=form_data.password,
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Update last login timestamp
    auth_service.update_user_last_login(user)

    # Create and return access token
    return auth_service.create_access_token_for_user(user)


@router.post(
    "/login-json",
    response_model=TokenResponse,
    summary="Login with JSON payload",
    description="Alternative login endpoint that accepts JSON data",
)
async def login_with_json(
    login_data: LoginRequest, auth_service: AuthService = Depends(get_auth_service)
) -> TokenResponse:
    """
    Login using JSON payload.

    This is an alternative to the OAuth2 form-based login that accepts
    JSON data instead of form-encoded data.

    Args:
        login_data: Login credentials as JSON
        auth_service: Authentication service dependency

    Returns:
        TokenResponse: Access token and metadata

    Raises:
        HTTPException 401: If credentials are invalid
    """
    user = auth_service.authenticate_user(
        email=login_data.email, password=login_data.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )

    # Update last login timestamp
    auth_service.update_user_last_login(user)

    # Create and return access token
    return auth_service.create_access_token_for_user(user)


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user profile",
    description="Get the profile information for the currently authenticated user",
)
async def get_current_user_profile(
    current_user: User = Depends(get_current_active_user),
) -> UserResponse:
    """
    Get current user information.

    Returns the profile information for the currently authenticated user.
    Requires a valid JWT token in the Authorization header.

    Args:
        current_user: Current authenticated user (from JWT token)

    Returns:
        UserResponse: Current user's profile information
    """
    return UserResponse.from_orm(current_user)


@router.post(
    "/refresh",
    response_model=TokenResponse,
    summary="Refresh access token",
    description="Generate a new access token for the current user",
)
async def refresh_token(
    current_user: User = Depends(get_current_active_user),
    auth_service: AuthService = Depends(get_auth_service),
) -> TokenResponse:
    """
    Refresh access token.

    Creates a new JWT token for the current user. Useful for extending
    sessions without requiring the user to log in again.

    Args:
        current_user: Current authenticated user
        auth_service: Authentication service dependency

    Returns:
        TokenResponse: New access token
    """
    return auth_service.create_access_token_for_user(current_user)


@router.post(
    "/deactivate",
    response_model=UserResponse,
    summary="Deactivate user account",
    description="Deactivate the current user's account",
)
async def deactivate_account(
    current_user: User = Depends(get_current_active_user),
    auth_service: AuthService = Depends(get_auth_service),
) -> UserResponse:
    """
    Deactivate the current user's account.

    This sets the user's is_active flag to False, effectively
    disabling their account.

    Args:
        current_user: Current authenticated user
        auth_service: Authentication service dependency

    Returns:
        UserResponse: Updated user information
    """
    return auth_service.deactivate_user(current_user)
