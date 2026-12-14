from typing import Annotated

from fastapi import APIRouter, Depends

from app.deps import get_current_user
from app.ml.categories import CATEGORIES
from app.models import User

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[str])
def list_categories(_: Annotated[User, Depends(get_current_user)]):
    return list(CATEGORIES)
