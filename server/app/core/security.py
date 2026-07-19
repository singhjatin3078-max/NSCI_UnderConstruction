from datetime import datetime, timedelta, timezone
# pyrefly: ignore [missing-import]
from jose import jwt, JWTError
# pyrefly: ignore [missing-import]
from passlib.context import CryptContext
from typing import Dict, Any, Optional
from app.core.config import settings
from app.core.logger import logger

# Initialize passlib context with bcrypt hashing scheme
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

ALGORITHM = "HS256"

def hash_password(password: str) -> str:
    """
    Hashes a plain text password using bcrypt.
    """
    hashed = pwd_context.hash(password)
    logger.info("Password Hashed")
    return hashed

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifies a plain text password against a hashed password.
    """
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """
    Generates a secure JWT access token.
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    logger.info("JWT Created")
    return encoded_jwt

def decode_access_token(token: str) -> Dict[str, Any]:
    """
    Decodes a JWT access token and returns the payload dictionary.
    Raises JWTError if verification fails.
    """
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError as e:
        logger.warning(f"JWT Verification Failed: {e}")
        raise e
