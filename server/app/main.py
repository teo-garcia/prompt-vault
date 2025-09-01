"""
Main FastAPI application for Prompt Vault.

This is the entry point of our API. It sets up the FastAPI application,
configures middleware, includes routers, and handles startup events.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .controllers import auth_controller
from .utils.database import create_db_and_tables


def create_app() -> FastAPI:
    """
    Create and configure the FastAPI application.

    Returns:
        Configured FastAPI application instance
    """
    # Create FastAPI application instance
    app = FastAPI(
        title=settings.api_title,
        description=settings.api_description,
        version=settings.api_version,
        docs_url="/docs" if settings.debug else None,  # Swagger UI
        redoc_url="/redoc" if settings.debug else None,  # ReDoc
        debug=settings.debug,
    )

    # Configure CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=settings.cors_allow_credentials,
        allow_methods=settings.cors_allow_methods,
        allow_headers=settings.cors_allow_headers,
    )

    # Include API routers
    app.include_router(auth_controller.router)

    return app


# Create the application instance
app = create_app()


@app.on_event("startup")
async def startup_event():
    """
    Application startup event handler.

    This runs when the FastAPI app starts up.
    It creates all database tables if they don't exist.
    """
    create_db_and_tables()


@app.get(
    "/health",
    tags=["Health"],
    summary="Health check endpoint",
    description="Returns the current status of the API",
)
async def health_check():
    """
    Health check endpoint.

    Returns basic status information about the API.
    Useful for monitoring, load balancers, and deployment checks.
    """
    return {
        "status": "ok",
        "message": "Prompt Vault API is running",
        "version": settings.api_version,
        "environment": settings.environment,
    }


@app.get(
    "/",
    tags=["Root"],
    summary="API root endpoint",
    description="Welcome message and basic API information",
)
async def root():
    """
    Root endpoint with API information.
    """
    return {
        "message": f"Welcome to {settings.api_title}",
        "version": settings.api_version,
        "docs": "/docs" if settings.debug else "Documentation disabled in production",
        "health": "/health",
    }
