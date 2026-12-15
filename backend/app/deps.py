from functools import lru_cache
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.db import get_db
from app.ml.classifier import Classifier
from app.models import User
from app.security import decode_access_token
from app.services.microsoft_graph import MicrosoftGraphService

_bearer = HTTPBearer(auto_error=False)


def get_current_user(
    creds: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
    db: Annotated[Session, Depends(get_db)],
) -> User:
    unauthorized = HTTPException(401, "No autenticado", headers={"WWW-Authenticate": "Bearer"})
    if creds is None:
        raise unauthorized
    try:
        user_id = int(decode_access_token(creds.credentials)["sub"])
    except (jwt.InvalidTokenError, ValueError):
        raise unauthorized from None
    user = db.get(User, user_id)
    if user is None:
        raise unauthorized
    return user  # el rol sale de la BD, no del token


def get_classifier(request: Request) -> Classifier:
    return request.app.state.classifier


@lru_cache
def get_graph_service() -> MicrosoftGraphService:
    # una sola instancia: reutiliza el cliente httpx en vez de abrir uno por petición
    return MicrosoftGraphService()


def require_role(*roles: str):
    def checker(user: Annotated[User, Depends(get_current_user)]) -> User:
        if user.role.name not in roles:
            raise HTTPException(403, "No tienes permiso para esta acción")
        return user

    return checker
