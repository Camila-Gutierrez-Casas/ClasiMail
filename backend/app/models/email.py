from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Index, UniqueConstraint, false, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Email(Base):
    __tablename__ = "emails"
    __table_args__ = (
        UniqueConstraint("linked_account_id", "graph_message_id", name="uq_emails_account_message"),
        Index("ix_emails_owner_category", "owner_user_id", "predicted_category"),
        Index("ix_emails_owner_received", "owner_user_id", "received_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    linked_account_id: Mapped[int | None] = mapped_column(ForeignKey("linked_accounts.id"))
    graph_message_id: Mapped[str | None]
    subject: Mapped[str]
    body: Mapped[str]
    body_preview: Mapped[str | None]
    sender: Mapped[str | None]
    source_account: Mapped[str | None]
    has_attachments: Mapped[bool] = mapped_column(server_default=false())
    original_category: Mapped[str]
    predicted_category: Mapped[str]
    confidence: Mapped[float]
    was_corrected: Mapped[bool] = mapped_column(server_default=false())
    is_synced_from_microsoft: Mapped[bool]
    received_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
