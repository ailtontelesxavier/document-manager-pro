from pwdlib import PasswordHash

# Use Argon2 which doesn't have password length limitations like bcrypt
pwd_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """Hash password using Argon2."""
    return pwd_hash.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    """Verify password against hash using Argon2."""
    return pwd_hash.verify(password, password_hash)
