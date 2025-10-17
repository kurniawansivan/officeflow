from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.core.config import settings

_scheme = HTTPBearer(auto_error=False)

def create_access_token(claims: dict) -> str:
    # claims expected: {"user_id": int, "email": str, "role": str}
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expires_minutes)
    payload = {**claims, "exp": expire, "type": "access"}
    return jwt.encode(payload, settings.secret_key, algorithm=settings.jwt_algorithm)

def decode_token(token: str) -> dict:
    try:
        data = jwt.decode(token, settings.secret_key, algorithms=[settings.jwt_algorithm])
        if data.get("type") != "access":
            raise JWTError("wrong token type")
        return data
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid token")

def get_current_user_claims(creds: HTTPAuthorizationCredentials = Depends(_scheme)) -> dict:
    if not creds or creds.scheme.lower() != "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="missing token")
    return decode_token(creds.credentials)
