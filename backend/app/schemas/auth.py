import re
from typing import Annotated

from pydantic import AfterValidator, BaseModel, Field, StringConstraints, field_validator

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _normalize_email(value: str) -> str:
    value = value.strip().lower()
    if not _EMAIL_RE.match(value):
        raise ValueError("Correo electrónico no válido")
    return value


# shortcut: regex simple, sin EmailStr (email-validator no aprobado); cambiar si se aprueba.
Email = Annotated[str, AfterValidator(_normalize_email)]


class RegisterIn(BaseModel):
    full_name: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)
    ]
    email: Email
    password: str = Field(min_length=8)

    @field_validator("password")
    @classmethod
    def _max_72_bytes(cls, value: str) -> str:
        # bcrypt solo admite 72 bytes; por encima lanza ValueError.
        if len(value.encode()) > 72:
            raise ValueError("La contraseña no puede superar 72 bytes")
        return value


class LoginIn(BaseModel):
    email: Email
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str


class UserOut(BaseModel):
    id: int
    full_name: str
    email: str
    role: str
