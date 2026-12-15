from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.ml.classifier import Classifier
from app.models import Email
from app.schemas.email import EmailClassifyIn


class EmailService:
    def __init__(self, db: Session):
        self.db = db

    def create_classified_email(
        self, owner_user_id: int, data: EmailClassifyIn, classifier: Classifier
    ) -> Email:
        category, confidence = classifier.classify_email(data.subject, data.body)
        email = Email(
            owner_user_id=owner_user_id,
            subject=data.subject,
            body=data.body,
            sender=data.sender,
            original_category=category,
            predicted_category=category,
            confidence=confidence,
            is_synced_from_microsoft=False,
            received_at=datetime.now(UTC),
        )
        self.db.add(email)
        self.db.commit()
        self.db.refresh(email)
        return email
