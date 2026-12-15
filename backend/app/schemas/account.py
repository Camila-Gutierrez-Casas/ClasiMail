from datetime import datetime

from pydantic import BaseModel, ConfigDict


class LinkedAccountOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    account_email: str
    is_active: bool
    created_at: datetime


class ConnectOut(BaseModel):
    authorization_url: str
