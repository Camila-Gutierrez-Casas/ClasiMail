from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from app.db import get_db
from app.deps import get_current_user
from app.models import User
from app.schemas.account import LinkedAccountOut
from app.services.account_service import AccountService

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.get("", response_model=list[LinkedAccountOut])
def list_accounts(
    user: Annotated[User, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
):
    return AccountService(db).list_accounts(user.id)


@router.delete("/{account_id}", status_code=204)
def revoke_account(
    account_id: int,
    user: Annotated[User, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
):
    if not AccountService(db).revoke(user.id, account_id):
        raise HTTPException(404, "Cuenta no encontrada")
    return Response(status_code=204)
