from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.jwt.models import User
from app.jwt.schemas import TokenPayload
from app.dbx import get_db
from app.redis_client import redis_client
from app.jwt.settings import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

BLACKLIST_PREFIX = "jwt_blacklist"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")


async def blacklist_token(token: str, exp: int):
    ttl = exp - int(datetime.utcnow().timestamp())
    if ttl < 0:
        ttl = 0
    await redis_client.set(f"{BLACKLIST_PREFIX}:{token}", "blacklisted", ex=ttl)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def create_access_token(subject: str, expires_delta: Optional[timedelta] = None) -> str:
    now = datetime.utcnow()
    expire = now + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode = {"exp": int(expire.timestamp()), "sub": subject}
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


async def decode_access_token(token: str) -> TokenPayload:
    try:
        # Check blacklist
        is_blacklisted = await redis_client.get(f"{BLACKLIST_PREFIX}:{token}")
        if is_blacklisted:
            raise HTTPException(
                status_code=401,
                detail="Token has been logged out",
                headers={"WWW-Authenticate": "Bearer"}
            )

        # Normal decode
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return TokenPayload.model_validate(payload)

    except JWTError as e:
        raise HTTPException(
            status_code=401,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"}
        ) from e


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
) -> User:
    payload = await decode_access_token(token)
    username = payload.sub

    user = await get_user_by_username(db, username)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


async def get_user_by_username(db: AsyncSession, username: str) -> Optional[User]:
    q = await db.execute(select(User).where(User.username == username))
    return q.scalars().first()
