from sqlalchemy import select

from app.models import User
from app.security import verify_password

URL = "/api/v1/auth/register"
VALID = {"full_name": "Ana Prueba", "email": "Ana.Prueba@Example.com", "password": "clave-segura-1"}


def test_register_ok(api_client):
    r = api_client.post(URL, json=VALID)
    assert r.status_code == 201
    body = r.json()
    assert body["role"] == "usuario"
    assert body["email"] == "ana.prueba@example.com"
    assert "password" not in body and "password_hash" not in body


def test_register_duplicate_other_case(api_client):
    assert api_client.post(URL, json=VALID).status_code == 201
    r = api_client.post(URL, json={**VALID, "email": "ANA.PRUEBA@EXAMPLE.COM"})
    assert r.status_code == 409
    assert r.json()["detail"] == "Ya existe una cuenta con ese correo"


def test_register_short_password(api_client):
    assert api_client.post(URL, json={**VALID, "password": "1234567"}).status_code == 422


def test_register_password_over_72_bytes(api_client):
    assert api_client.post(URL, json={**VALID, "password": "ñ" * 37}).status_code == 422


def test_register_invalid_email(api_client):
    assert api_client.post(URL, json={**VALID, "email": "no-es-correo"}).status_code == 422


def test_register_empty_name(api_client):
    assert api_client.post(URL, json={**VALID, "full_name": "   "}).status_code == 422


def test_register_stores_hash(api_client, db):
    api_client.post(URL, json=VALID)
    user = db.scalar(select(User).where(User.email == "ana.prueba@example.com"))
    assert user.password_hash != VALID["password"]
    assert verify_password(VALID["password"], user.password_hash)
