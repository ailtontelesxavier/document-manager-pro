from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.db.postgres import get_db_session
from app.schemas.auth import LoginIn, RegisterIn, TokenOut, UserOut
from app.services.auth_service import AuthService

router = APIRouter(prefix='/auth', tags=['auth'])


@router.post('/register', response_model=TokenOut)
async def register(payload: RegisterIn, db: AsyncSession = Depends(get_db_session)):
    _, token = await AuthService(db).register(payload)
    return TokenOut(access_token=token)


@router.post('/login', response_model=TokenOut)
async def login(payload: LoginIn, db: AsyncSession = Depends(get_db_session)):
    _, token = await AuthService(db).login(payload)
    return TokenOut(access_token=token)


@router.get('/me', response_model=UserOut)
async def me(user=Depends(get_current_user)):
    return user
