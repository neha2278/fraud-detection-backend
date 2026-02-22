
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

# JWT configuration
SECRET_KEY: str = "SECRET123"
ALGORITHM: str = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

# Password hashing configuration
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
BCRYPT_MAX_LENGTH: int = 72  # bcrypt cannot handle passwords longer than 72 bytes

def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt.
    Truncate to 72 characters for bcrypt compatibility.
    """
    truncated_password = password[:72]
    return pwd_context.hash(truncated_password)

def verify_password(password: str, hashed: str) -> bool:
    """
    Verify a plain password against a hashed password.
    Truncate the plain password to 72 characters for bcrypt compatibility.
    """
    truncated_password = password[:72]
    return pwd_context.verify(truncated_password, hashed)

def create_access_token(data: dict, expires_minutes: int = ACCESS_TOKEN_EXPIRE_MINUTES) -> str:
    """
    Create a JWT access token with an expiration time.
    
    Args:
        data: Dictionary containing payload data.
        expires_minutes: Expiration time in minutes (default 60 minutes).
    
    Returns:
        Encoded JWT token as a string.
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)