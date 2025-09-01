"""
User-related database models.

This module contains all database models related to users, including
the main User model and related models like favorites and ratings.
"""

from datetime import datetime

from sqlmodel import Field, SQLModel


class UserBase(SQLModel):
    """
    Base user model containing shared fields.

    This contains fields that are common between different user schemas
    (create, update, public response, etc.)
    """

    email: str = Field(
        index=True,
        unique=True,
        max_length=255,
        description="User's email address (must be unique)",
    )
    full_name: str | None = Field(
        default=None, max_length=255, description="User's full name"
    )
    is_active: bool = Field(
        default=True, description="Whether the user account is active"
    )


class User(UserBase, table=True):
    """
    User database model.

    This is the actual database table for users. It includes all fields
    from UserBase plus database-specific fields like ID and password hash.
    """

    __tablename__ = "users"  # Explicit table name

    id: int | None = Field(
        default=None, primary_key=True, index=True, description="Unique user identifier"
    )

    password_hash: str = Field(
        max_length=255,
        description="Bcrypt hashed password (never store plain passwords!)",
    )

    # Audit timestamps
    created_at: datetime = Field(
        default_factory=datetime.utcnow, description="When the user account was created"
    )
    updated_at: datetime | None = Field(
        default=None, description="When the user account was last updated"
    )


class Prompt(SQLModel, table=True):
    """
    Prompt database model.

    Represents a prompt template that users can create and share.
    """

    __tablename__ = "prompts"

    id: int | None = Field(default=None, primary_key=True)

    title: str = Field(
        max_length=255, index=True, description="Prompt title for easy identification"
    )
    body: str = Field(
        max_length=10000,
        description="The actual prompt content (can contain variables like {{name}})",
    )
    description: str | None = Field(
        default=None,
        max_length=1000,
        description="Optional description of what the prompt does",
    )
    is_public: bool = Field(
        default=False, description="Whether this prompt is visible to other users"
    )

    # Foreign key to User
    owner_id: int = Field(
        foreign_key="users.id",
        index=True,
        description="ID of the user who created this prompt",
    )

    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime | None = Field(default=None)


class Tag(SQLModel, table=True):
    """
    Tag model for categorizing prompts.
    """

    __tablename__ = "tags"

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(
        max_length=50, unique=True, index=True, description="Tag name (must be unique)"
    )
    description: str | None = Field(
        default=None, max_length=255, description="Optional tag description"
    )
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Favorite(SQLModel, table=True):
    """
    User favorites - tracks which users have favorited which prompts.
    """

    __tablename__ = "favorites"

    user_id: int = Field(
        foreign_key="users.id",
        primary_key=True,
        description="ID of the user who favorited the prompt",
    )
    prompt_id: int = Field(
        foreign_key="prompts.id",
        primary_key=True,
        description="ID of the favorited prompt",
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow, description="When the favorite was added"
    )


class Rating(SQLModel, table=True):
    """
    User ratings for prompts (1-5 stars).
    """

    __tablename__ = "ratings"

    id: int | None = Field(default=None, primary_key=True)

    user_id: int = Field(
        foreign_key="users.id",
        index=True,
        description="ID of the user who gave the rating",
    )
    prompt_id: int = Field(
        foreign_key="prompts.id", index=True, description="ID of the rated prompt"
    )
    score: int = Field(ge=1, le=5, description="Rating score (1-5 stars)")

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime | None = Field(default=None)
