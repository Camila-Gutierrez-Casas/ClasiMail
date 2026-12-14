import sys

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.db import SessionLocal
from app.models import Role, User
from app.security import hash_password

FULL_NAMES = {"admin": "Administración", "secretaria": "Secretaría"}


def seed_users(db: Session, accounts: dict[str, tuple[str, str]]) -> list[str]:
    """Crea las cuentas que falten (rol -> (correo, contraseña)). Idempotente."""
    messages = []
    for role_name, (email, password) in accounts.items():
        email = email.strip().lower()
        if db.scalar(select(User).where(User.email == email)):
            messages.append(f"{role_name}: ya existía ({email})")
            continue
        role = db.scalar(select(Role).where(Role.name == role_name))
        db.add(
            User(
                full_name=FULL_NAMES[role_name],
                email=email,
                password_hash=hash_password(password),
                role_id=role.id,
            )
        )
        messages.append(f"{role_name}: creada ({email})")
    db.commit()
    return messages


def main() -> None:
    values = {
        "SEED_ADMIN_EMAIL": settings.SEED_ADMIN_EMAIL,
        "SEED_ADMIN_PASSWORD": settings.SEED_ADMIN_PASSWORD,
        "SEED_SECRETARIA_EMAIL": settings.SEED_SECRETARIA_EMAIL,
        "SEED_SECRETARIA_PASSWORD": settings.SEED_SECRETARIA_PASSWORD,
    }
    missing = [name for name, value in values.items() if not value]
    if missing:
        print(f"Faltan variables de entorno: {', '.join(missing)}")
        sys.exit(1)
    accounts = {
        "admin": (values["SEED_ADMIN_EMAIL"], values["SEED_ADMIN_PASSWORD"]),
        "secretaria": (values["SEED_SECRETARIA_EMAIL"], values["SEED_SECRETARIA_PASSWORD"]),
    }
    with SessionLocal() as db:
        for message in seed_users(db, accounts):
            print(message)


if __name__ == "__main__":
    main()
