from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from passlib.context import CryptContext
from app.config import get_settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def hash_password(password: str) -> str:
    return pwd_context.hash(password)
def verify_password(password: str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)
def create_access_token(subject: str):
    settings = get_settings()
    expires = settings.access_token_expire_minutes * 60
    payload = {"sub": subject, "exp": datetime.now(timezone.utc) + timedelta(seconds=expires), "type": "access"}
    return jwt.encode(payload, settings.secret_key, algorithm="HS256"), expires
def decode_access_token(token: str):
    try:
        payload = jwt.decode(token, get_settings().secret_key, algorithms=["HS256"])
        return payload.get("sub") if payload.get("type") == "access" else None
    except JWTError:
        return None
