import pytest
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.models import LinkedAccount, Role, User


def _user(db) -> User:
    role_id = db.scalar(select(Role.id).where(Role.name == "usuario"))
    user = User(full_name="U", email="u-la@example.com", password_hash="h", role_id=role_id)
    db.add(user)
    db.flush()
    return user


def test_crear_cuenta_con_valores_por_defecto(db):
    user = _user(db)
    acc = LinkedAccount(user_id=user.id, account_email="a@outlook.com")
    db.add(acc)
    db.flush()
    db.refresh(acc)
    assert acc.is_active is True
    assert acc.created_at is not None
    assert acc.access_token_enc is None


def test_cuenta_duplicada_por_usuario_rechazada(db):
    user = _user(db)
    db.add(LinkedAccount(user_id=user.id, account_email="a@outlook.com"))
    db.flush()
    db.add(LinkedAccount(user_id=user.id, account_email="a@outlook.com"))
    with pytest.raises(IntegrityError):
        db.flush()
