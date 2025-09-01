"""
Database connection and session management utilities.

This module provides database connection setup and session management
for the FastAPI application.
"""

from sqlmodel import Session, SQLModel, create_engine

from ..config import settings

# Create the database engine
engine = create_engine(
    settings.database_url,
    echo=settings.database_echo,  # Log SQL queries in development
    pool_pre_ping=True,  # Validates connections before use
    pool_recycle=300,  # Recycle connections every 5 minutes
)


def create_db_and_tables():
    """
    Create all database tables.

    This function uses SQLModel's metadata to create all tables
    defined in our models. It's idempotent - safe to run multiple times.
    """
    SQLModel.metadata.create_all(engine)


def get_session():
    """
    Dependency function to get a database session.

    This is a FastAPI dependency that provides a database session
    to our route handlers. It ensures proper session lifecycle:
    - Creates a new session for each request
    - Automatically closes the session when done
    - Handles rollback in case of errors

    Usage in FastAPI routes:
        def some_route(session: Session = Depends(get_session)):
            # Use session here
    """
    with Session(engine) as session:
        yield session
