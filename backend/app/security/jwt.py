from datetime import datetime, timedelta, timezone

from jose import jwt

from app.core.config import get_settings

ALGORITHM = 'HS256'


def create_access_token(subject: str) -> str:
    settings = get_settings()
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {'sub': subject, 'exp': expires_at}
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=ALGORITHM)
