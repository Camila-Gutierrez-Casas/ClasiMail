from dataclasses import replace
from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
import pytest
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import delete, select

import app.security as security
from app.db import get_db
from app.deps import require_role
from app.models import Role, User
from app.security import hash_password

REGISTER = "/api/v1/auth/register"
LOGIN = "/api/v1/auth/login"
ME = "/api/v1/auth/me"
CREDS = {"full_name": "Ana Prueba", "email": "ana.prueba@example.com", "password": "clave-segura-1"}
SECRET = "test-secret-no-usar-en-produccion-0123456789"


@pytest.fixture
def registered(api_client):
    r = api_client.post(REGISTER, json=CREDS)
    assert r.status_code == 201
    return r.json()


def _token(sub, secret=SECRET, exp_delta=timedelta(minutes=5)):
    exp = datetime.now(UTC) + exp_delta
    return jwt.encode({"sub": str(sub), "exp": exp}, secret, algorithm="HS256")


def _auth(token):
    return {"Authorization": f"Bearer {token}"}


def test_login_ok(api_client, registered):
    r = api_client.post(LOGIN, json={"email": CREDS["email"], "password": CREDS["password"]})
    assert r.status_code == 200
    body = r.json()
    assert body["token_type"] == "bearer" and body["role"] == "usuario"
    claims = jwt.decode(body["access_token"], SECRET, algorithms=["HS256"])
    assert claims["sub"] == str(registered["id"]) and claims["role"] == "usuario"


def test_login_email_other_case(api_client, registered):
    body = {"email": "ANA.Prueba@Example.COM", "password": CREDS["password"]}
    r = api_client.post(LOGIN, json=body)
    assert r.status_code == 200


def test_login_same_error_for_unknown_email_and_wrong_password(api_client, registered):
    unknown = api_client.post(LOGIN, json={"email": "nadie@example.com", "password": "clave-1234"})
    wrong = api_client.post(LOGIN, json={"email": CREDS["email"], "password": "otra-clave-123"})
    assert unknown.status_code == wrong.status_code == 401
    assert unknown.json() == wrong.json() == {"detail": "Correo o contraseña incorrectos"}


def test_login_invalid_hash_in_db_is_401(api_client, db, registered):
    db.get(User, registered["id"]).password_hash = "no-es-un-hash"
    db.flush()
    r = api_client.post(LOGIN, json={"email": CREDS["email"], "password": CREDS["password"]})
    assert r.status_code == 401


def test_me_ok(api_client, registered):
    token = api_client.post(LOGIN, json=CREDS).json()["access_token"]
    r = api_client.get(ME, headers=_auth(token))
    assert r.status_code == 200
    body = r.json()
    assert body == {
        "id": registered["id"],
        "full_name": "Ana Prueba",
        "email": CREDS["email"],
        "role": "usuario",
    }


def test_me_without_token(api_client):
    r = api_client.get(ME)
    assert r.status_code == 401
    assert r.headers["www-authenticate"] == "Bearer"


def test_me_expired_token(api_client, registered):
    token = _token(registered["id"], exp_delta=timedelta(minutes=-5))
    assert api_client.get(ME, headers=_auth(token)).status_code == 401


def test_me_tampered_token(api_client, registered):
    good = _token(registered["id"])
    head, payload, sig = good.split(".")
    flipped = ("A" if sig[0] != "A" else "B") + sig[1:]
    assert api_client.get(ME, headers=_auth(f"{head}.{payload}.{flipped}")).status_code == 401


def test_me_token_signed_with_other_key(api_client, registered):
    token = _token(registered["id"], secret="otra-clave-de-prueba-0123456789-abcdef")
    assert api_client.get(ME, headers=_auth(token)).status_code == 401


def test_me_token_non_numeric_sub(api_client):
    assert api_client.get(ME, headers=_auth(_token("abc"))).status_code == 401


def test_me_user_no_longer_exists(api_client, db, registered):
    token = api_client.post(LOGIN, json=CREDS).json()["access_token"]
    db.execute(delete(User).where(User.id == registered["id"]))
    db.flush()
    assert api_client.get(ME, headers=_auth(token)).status_code == 401


def test_require_role(db):
    app = FastAPI()
    app.dependency_overrides[get_db] = lambda: db

    @app.get("/solo-admin")
    def solo_admin(user: Annotated[User, Depends(require_role("admin"))]):
        return {"id": user.id}

    admin_role = db.scalar(select(Role).where(Role.name == "admin"))
    usuario = User(full_name="U", email="u@example.com", password_hash=hash_password("x" * 8),
                   role=db.scalar(select(Role).where(Role.name == "usuario")))
    admin = User(full_name="A", email="a@example.com", password_hash=hash_password("x" * 8),
                 role=admin_role)
    db.add_all([usuario, admin])
    db.flush()

    c = TestClient(app)
    assert c.get("/solo-admin").status_code == 401
    r = c.get("/solo-admin", headers=_auth(security.create_access_token(usuario.id, "usuario")))
    assert r.status_code == 403
    assert r.json()["detail"] == "No tienes permiso para esta acción"
    # el rol sale de la BD: un token que dice "admin" no sirve a un usuario
    assert c.get("/solo-admin", headers=_auth(security.create_access_token(usuario.id, "admin"))
                 ).status_code == 403
    r = c.get("/solo-admin", headers=_auth(security.create_access_token(admin.id, "admin")))
    assert r.status_code == 200 and r.json() == {"id": admin.id}


def test_create_access_token_requires_secret(monkeypatch):
    monkeypatch.setattr(security, "settings", replace(security.settings, JWT_SECRET=""))
    with pytest.raises(RuntimeError, match="JWT_SECRET"):
        security.create_access_token(1, "usuario")
    with pytest.raises(RuntimeError, match="JWT_SECRET"):
        security.decode_access_token("x.y.z")
