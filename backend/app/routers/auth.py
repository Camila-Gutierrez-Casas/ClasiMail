from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.deps import get_current_user
from app.models import User
from app.schemas.auth import LoginIn, RegisterIn, TokenOut, UserOut
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


def _user_out(user: User) -> UserOut:
    return UserOut(id=user.id, full_name=user.full_name, email=user.email, role=user.role.name)


@router.post("/register", status_code=201, response_model=UserOut)
def register(data: RegisterIn, db: Annotated[Session, Depends(get_db)]):
    return _user_out(AuthService(db).register(data))


@router.post("/login", response_model=TokenOut)
def login(data: LoginIn, db: Annotated[Session, Depends(get_db)]):
    return AuthService(db).login(data)


@router.get("/me", response_model=UserOut)
def me(user: Annotated[User, Depends(get_current_user)]):
    return _user_out(user)
