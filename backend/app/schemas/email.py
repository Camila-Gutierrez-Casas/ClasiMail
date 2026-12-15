from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints

NonBlank = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class EmailClassifyIn(BaseModel):
    subject: NonBlank
    body: NonBlank
    sender: str | None = None


class EmailOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    subject: str
    body: str
    body_preview: str | None
    sender: str | None
    source_account: str | None
    predicted_category: str
    confidence: float
    is_synced_from_microsoft: bool
    received_at: datetime
    has_attachments: bool
    original_category: str
    was_corrected: bool


class EmailClassifyResponse(BaseModel):
    email: EmailOut
    model_version: str
