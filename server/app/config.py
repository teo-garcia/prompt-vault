"""
Application configuration using Pydantic Settings.

This module centralizes all configuration management for the application.
Settings are loaded from environment variables, .env files, or defaults.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings with environment variable support.

    All these values can be overridden by setting environment variables
    with the same names (case insensitive).

    Example:
        export DATABASE_URL="postgresql://user:pass@localhost/db"
        export JWT_SECRET="my-secret-key"
    """

    # Database Configuration
    database_url: str = (
        "postgresql+psycopg://promptvault:promptvault@localhost:5432/promptvault"
    )
    database_echo: bool = True  # Log SQL queries in development

    # JWT Authentication Configuration
    jwt_secret: str = "change-me-in-production-please-use-a-secure-random-key"
    jwt_algorithm: str = "HS256"
    jwt_expire_hours: int = 24

    # API Configuration
    api_title: str = "Prompt Vault API"
    api_description: str = (
        "A clean place to save, version, discover, and reuse high-quality AI prompts"
    )
    api_version: str = "0.1.0"

    # CORS Configuration
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    cors_allow_credentials: bool = True
    cors_allow_methods: list[str] = ["*"]
    cors_allow_headers: list[str] = ["*"]

    # Environment
    environment: str = "development"
    debug: bool = True

    class Config:
        env_file = ".env"
        extra = "ignore"  # Ignore extra environment variables


# Global settings instance
settings = Settings()
