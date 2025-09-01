"""
Password hashing and verification utilities.

This module provides secure password hashing using bcrypt.
Never store plain text passwords!
"""

from passlib.context import CryptContext

# Password hashing context using bcrypt
# bcrypt is a secure, adaptive hashing function designed for passwords
pwd_context = CryptContext(
    schemes=["bcrypt"],  # Use bcrypt algorithm
    deprecated="auto",  # Automatically handle deprecated schemes
)


def hash_password(password: str) -> str:
    """
    Hash a plain password using bcrypt.

    Args:
        password: The plain text password to hash

    Returns:
        The hashed password as a string

    Example:
        >>> hashed = hash_password("mypassword123")
        >>> print(hashed)
        $2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password.

    Args:
        plain_password: The password to check
        hashed_password: The stored hash to verify against

    Returns:
        True if the password matches, False otherwise

    Example:
        >>> is_valid = verify_password("mypassword123", stored_hash)
        >>> print(is_valid)
        True
    """
    return pwd_context.verify(plain_password, hashed_password)
