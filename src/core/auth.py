import bcrypt
import jwt
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.core.settings import get_settings
from src.core.database import get_session
from src.models.schemas.user import User


settings = get_settings()
security = HTTPBearer()

def hash_password(password: str):
    password_bytes = password.encode()[:72]
    hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
    return hashed_password.decode()

def verity_password(clean_password: str, hashed_password: str):
    return bcrypt.checkpw(password=clean_password, hashed_password=hashed_password)

def create_access_token(subject: str, **kwargs):
    now = datetime.now(timezone(timedelta(hours=3)))
    exp = now + timedelta(hours=2)
    payload = {
        'iat': int(now.timestamp()),
        'exp': int(exp.timestamp()),
        'sub': str(subject)
    }
    return jwt.encode(
        payload=payload, key=settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM
    )

def decode_access_token(token: str):
    return jwt.decode(
        jwt=token, key=settings.SECRET_KEY, algorithms=[settings.JWT_ALGORITHM,]
    )

async def get_current_user(
        credentails: HTTPAuthorizationCredentials = Depends(security),
        session: AsyncSession = Depends(get_session)
):
    token = credentails.credentials
    payload = decode_access_token(token)

    if not payload or not 'sub' in payload:
        raise HTTPException(
            detail='Not',
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
    user_id = payload['sub']
    query = select(User).where(User.id == user_id)
    res = (await session.execute(query)).scalar_one_or_none()
    if not res:
        raise HTTPException(
            detail='not found',
            status_code=status.HTTP_404_NOT_FOUND
        )
    return res


