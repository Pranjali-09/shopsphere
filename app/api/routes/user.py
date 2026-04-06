from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.db.session import get_session
from app.models.user import User
from app.utils.hashing import hash_password, verify_password
from app.core.security import create_access_token, create_refresh_token, verify_token

router = APIRouter()


@router.post("/register")
async def register(email: str, password: str, db: AsyncSession = Depends(get_session)):
    user = User(email=email, password=hash_password(password))
    db.add(user)
    await db.commit()
    return {"message": "User created"}

@router.post("/login")
async def login(email: str, password: str, db: AsyncSession = Depends(get_session)):
    result = await db.execute(select(User).where(User.email == email))
    user = result.scalar_one_or_none()

    if not user or not verify_password(password, user.password):
        return {"error": "Invalid credentials"}

    data = {"sub": str(user.id), "role": user.role}

    return {
        "access_token": create_access_token(data),
        "refresh_token": create_refresh_token(data)
    }

@router.post("/refresh")
async def refresh_token(refresh_token: str):
    payload = verify_token(refresh_token)

    if payload.get("type") != "refresh":
        return {"error": "Invalid refresh token"}

    data = {"sub": payload["sub"], "role": payload["role"]}

    return {
        "access_token": create_access_token(data)
    }