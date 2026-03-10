from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginIn, RegisterIn
from app.security.jwt import create_access_token
from app.security.password import hash_password, verify_password


class AuthService:
    def __init__(self, db: AsyncSession):
        self.users = UserRepository(db)

    async def register(self, payload: RegisterIn):
        existing = await self.users.get_by_email(payload.email)
        if existing:
            raise HTTPException(status_code=400, detail='E-mail já cadastrado')

        user = await self.users.create(
            full_name=payload.full_name,
            email=payload.email,
            password_hash=hash_password(payload.password),
        )
        token = create_access_token(str(user.id))
        return user, token

    async def login(self, payload: LoginIn):
        user = await self.users.get_by_email(payload.email)
        if not user or not verify_password(payload.password, user.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Credenciais inválidas')
        token = create_access_token(str(user.id))
        return user, token
