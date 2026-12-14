from dataclasses import replace

import pytest
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app import seed as seed_module
from app.models import Role, User
from app.security import verify_password
from app.seed import seed_users

ACCOUNTS = {
    "admin": ("Admin@Example.com ", "clave-admin-123"),
    "secretaria": ("secretaria@example.com", "clave-secre-456"),
}


def _users(db):
    return list(db.scalars(select(User)))


def test_crea_ambas_cuentas_con_rol(db):
    seed_users(db, ACCOUNTS)
    roles = {u.role.name for u in _users(db)}
    assert roles == {"admin", "secretaria"}


def test_segunda_ejecucion_no_duplica(db):
    seed_users(db, ACCOUNTS)
    messages = seed_users(db, ACCOUNTS)
    assert len(_users(db)) == 2
    assert all("ya existía" in m for m in messages)


def test_email_en_minusculas(db):
    seed_users(db, ACCOUNTS)
    emails = {u.email for u in _users(db)}
    assert "admin@example.com" in emails


def test_hash_no_es_la_contrasena(db):
    seed_users(db, ACCOUNTS)
    admin = db.scalar(select(User).where(User.email == "admin@example.com"))
    assert admin.password_hash != "clave-admin-123"
    assert verify_password("clave-admin-123", admin.password_hash)
    assert not verify_password("otra", admin.password_hash)


def test_salida_sin_contrasenas(db):
    out = " ".join(seed_users(db, ACCOUNTS))
    assert "clave-admin-123" not in out and "clave-secre-456" not in out


def test_existen_los_tres_roles(db):
    names = set(db.scalars(select(Role.name)))
    assert {"admin", "secretaria", "usuario"} <= names


def test_email_duplicado_rechazado(db):
    seed_users(db, ACCOUNTS)
    role_id = db.scalar(select(Role.id).where(Role.name == "usuario"))
    db.add(User(full_name="X", email="admin@example.com", password_hash="h", role_id=role_id))
    with pytest.raises(IntegrityError):
        db.flush()


def test_email_con_mayusculas_rechazado(db):
    role_id = db.scalar(select(Role.id).where(Role.name == "usuario"))
    db.add(User(full_name="X", email="Mayus@example.com", password_hash="h", role_id=role_id))
    with pytest.raises(IntegrityError):
        db.flush()


def test_main_sin_variables_termina_con_1(monkeypatch, capsys):
    fake = replace(
        seed_module.settings,
        SEED_ADMIN_EMAIL="",
        SEED_ADMIN_PASSWORD="",
        SEED_SECRETARIA_EMAIL="x@example.com",
        SEED_SECRETARIA_PASSWORD="clave-secre-456",
    )
    monkeypatch.setattr(seed_module, "settings", fake)
    with pytest.raises(SystemExit) as exc:
        seed_module.main()
    assert exc.value.code == 1
    out = capsys.readouterr().out
    assert "SEED_ADMIN_EMAIL" in out and "SEED_ADMIN_PASSWORD" in out
    assert "SEED_SECRETARIA" not in out and "clave-secre-456" not in out
