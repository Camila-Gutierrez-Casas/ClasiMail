from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas.auth import RegisterIn, UserOut
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=201, response_model=UserOut)
def register(data: RegisterIn, db: Annotated[Session, Depends(get_db)]):
    user = AuthService(db).register(data)
    return UserOut(id=user.id, full_name=user.full_name, email=user.email, role=user.role.name)
