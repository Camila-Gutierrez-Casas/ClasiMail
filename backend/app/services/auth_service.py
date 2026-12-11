from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Role, User
from app.schemas.auth import RegisterIn
from app.security import hash_password

EMAIL_TAKEN = "Ya existe una cuenta con ese correo"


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
