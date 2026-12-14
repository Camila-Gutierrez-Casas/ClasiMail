from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.deps import get_classifier, get_current_user
from app.ml.classifier import Classifier
from app.models import User
from app.schemas.email import EmailClassifyIn, EmailClassifyResponse
from app.services.email_service import EmailService

router = APIRouter(prefix="/emails", tags=["emails"])


@router.post("/classify", status_code=201, response_model=EmailClassifyResponse)
def classify(
    data: EmailClassifyIn,
    user: Annotated[User, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
    classifier: Annotated[Classifier, Depends(get_classifier)],
):
    email = EmailService(db).create_classified_email(user.id, data, classifier)
    return {"email": email, "model_version": classifier.model_version}
