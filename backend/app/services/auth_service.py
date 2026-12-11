from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Role, User
from app.schemas.auth import LoginIn, RegisterIn, TokenOut
from app.security import create_access_token, hash_password, verify_password

EMAIL_TAKEN = "Ya existe una cuenta con ese correo"
BAD_CREDENTIALS = "Correo o contraseña incorrectos"
# Hash ficticio: con correo inexistente se verifica igual, para que el tiempo no delate correos.
_DUMMY_HASH = hash_password("contraseña-ficticia")


def _password_ok(password: str, hashed: str) -> bool:
    try:
        return verify_password(password, hashed)
    except ValueError:  # hash mal formado en BD
        return False


class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def register(self, data: RegisterIn) -> User:
        if self.db.scalar(select(User.id).where(User.email == data.email)):
            raise HTTPException(409, EMAIL_TAKEN)
        role = self.db.scalar(select(Role).where(Role.name == "usuario"))
        user = User(
            full_name=data.full_name,
            email=data.email,
            password_hash=hash_password(data.password),
            role=role,
        )
        self.db.add(user)
        try:
            self.db.commit()
        except IntegrityError:  # otro registro con el mismo correo ganó la carrera
            self.db.rollback()
            raise HTTPException(409, EMAIL_TAKEN) from None
        return user

    def login(self, data: LoginIn) -> TokenOut:
        user = self.db.scalar(select(User).where(User.email == data.email))
        ok = _password_ok(data.password, user.password_hash if user else _DUMMY_HASH)
        if not user or not ok:
            raise HTTPException(401, BAD_CREDENTIALS)
        role = user.role.name
        return TokenOut(access_token=create_access_token(user.id, role), role=role)
