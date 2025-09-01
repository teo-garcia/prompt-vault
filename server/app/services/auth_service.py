"""
Authentication service layer.

This module contains the business logic for user authentication,
registration, and user management. It acts as an intermediary between
the controllers and the database models.
"""

from datetime import datetime

from sqlmodel import Session, select

from ..models.user import User
from ..schemas.auth_schemas import TokenResponse, UserCreateRequest, UserResponse
from ..utils.jwt import create_access_token, get_token_expiration_time
from ..utils.password import hash_password, verify_password


class AuthService:
    """
    Service class for authentication-related business logic.

    This class encapsulates all the business rules and operations
    related to user authentication and management.
    """

    def __init__(self, session: Session):
        """
        Initialize the auth service with a database session.

        Args:
            session: SQLModel database session
        """
        self.session = session

    def get_user_by_email(self, email: str) -> User | None:
        """
        Retrieve a user by their email address.

        Args:
            email: User's email address

        Returns:
            User object if found, None otherwise
        """
        statement = select(User).where(User.email == email)
        result = self.session.exec(statement)
        return result.first()

    def get_user_by_id(self, user_id: int) -> User | None:
        """
        Retrieve a user by their ID.

        Args:
            user_id: User's unique identifier

        Returns:
            User object if found, None otherwise
        """
        statement = select(User).where(User.id == user_id)
        result = self.session.exec(statement)
        return result.first()

    def create_user(self, user_data: UserCreateRequest) -> UserResponse:
        """
        Create a new user account.

        Args:
            user_data: User registration data

        Returns:
            Created user data (without sensitive information)

        Raises:
            ValueError: If email is already registered
        """
        # Check if user already exists
        existing_user = self.get_user_by_email(user_data.email)
        if existing_user:
            raise ValueError("Email already registered")

        # Hash the password
        hashed_password = hash_password(user_data.password)

        # Create new user
        db_user = User(
            email=user_data.email,
            full_name=user_data.full_name,
            password_hash=hashed_password,
            is_active=True,
            created_at=datetime.utcnow(),
        )

        # Save to database
        self.session.add(db_user)
        self.session.commit()
        self.session.refresh(db_user)

        # Return public user data
        return UserResponse.from_orm(db_user)

    def authenticate_user(self, email: str, password: str) -> User | None:
        """
        Authenticate a user with email and password.

        Args:
            email: User's email
            password: Plain text password

        Returns:
            User object if authentication successful, None otherwise
        """
        user = self.get_user_by_email(email)

        if not user:
            return None

        if not verify_password(password, user.password_hash):
            return None

        if not user.is_active:
            return None

        return user

    def create_access_token_for_user(self, user: User) -> TokenResponse:
        """
        Create an access token for a user.

        Args:
            user: User object to create token for

        Returns:
            Token response with access token and metadata
        """
        token_data = {"sub": user.email}
        access_token = create_access_token(token_data)

        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            expires_in=get_token_expiration_time(),
        )

    def get_current_user_from_token(self, token: str) -> User | None:
        """
        Get the current user from a JWT token.

        Args:
            token: JWT access token

        Returns:
            User object if token is valid, None otherwise
        """
        from ..utils.jwt import decode_access_token

        # Decode the token
        payload = decode_access_token(token)
        if not payload:
            return None

        # Extract email from token
        email = payload.get("sub")
        if not email:
            return None

        # Get user from database
        user = self.get_user_by_email(email)
        return user

    def update_user_last_login(self, user: User) -> None:
        """
        Update the user's last login timestamp.

        Args:
            user: User object to update
        """
        user.updated_at = datetime.utcnow()
        self.session.add(user)
        self.session.commit()

    def deactivate_user(self, user: User) -> UserResponse:
        """
        Deactivate a user account.

        Args:
            user: User object to deactivate

        Returns:
            Updated user data
        """
        user.is_active = False
        user.updated_at = datetime.utcnow()

        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)

        return UserResponse.from_orm(user)
