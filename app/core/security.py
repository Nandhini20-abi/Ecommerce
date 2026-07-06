from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Optional
from passlib.context import CryptContext
from jose import jwt, JWTError
from app.config import settings
from app.core.exceptions import AuthenticationFailureException

password_context = CryptContext(schemes=["argon2"], deprecated="auto")

def calculate_password_hash(password: str) -> str:
    return password_context.hash(password)

def verify_password_hash(plain_password: str, hashed_password: str) -> bool:
    return password_context.verify(plain_password, hashed_password)

def issue_access_token(payload: Dict[str, Any], lifetime: Optional[timedelta] = None) -> str:
    to_encode = payload.copy()
    expire = datetime.now(timezone.utc) + (lifetime if lifetime else timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": int(expire.timestamp())})
    return jwt.encode(to_encode, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)

def parse_access_token(token: str) -> Dict[str, Any]:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except JWTError:
        raise AuthenticationFailureException("Access token is invalid or has expired.")