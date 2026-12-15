from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.config import settings
from app.db import get_db
from app.deps import get_current_user, get_graph_service
from app.models import User
from app.schemas.account import ConnectOut
from app.services.account_service import MAX_ACTIVE_ACCOUNTS, AccountService
from app.services.microsoft_graph import MicrosoftGraphService

router = APIRouter(prefix="/microsoft", tags=["microsoft"])


@router.get("/connect", response_model=ConnectOut)
def connect(
    user: Annotated[User, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
    graph: Annotated[MicrosoftGraphService, Depends(get_graph_service)],
):
    if AccountService(db).count_active(user.id) >= MAX_ACTIVE_ACCOUNTS:
        raise HTTPException(
            409, "Ya tienes 3 cuentas Microsoft activas. Desvincula una para conectar otra."
        )
    return {"authorization_url": graph.build_authorization_url(user.id)}


@router.get("/callback")
def callback(
    db: Annotated[Session, Depends(get_db)],
    graph: Annotated[MicrosoftGraphService, Depends(get_graph_service)],
    code: str | None = None,
    state: str | None = None,
):
    ok = AccountService(db).link_from_callback(code, state, graph)
    return RedirectResponse(f"{settings.FRONTEND_URL}/usuario?linked={'ok' if ok else 'error'}")
