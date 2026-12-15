from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import func, select

from app.deps import get_graph_service
from app.main import app
from app.models import Email, LinkedAccount, User
from app.security import create_access_token
from app.services.account_service import AccountService
from app.services.crypto import decrypt, encrypt
from app.services.microsoft_graph import GraphError, create_state
from tests.fakes import FakeGraphService

CREDS = {"full_name": "Ana Cuentas", "email": "ana.cuentas@example.com", "password": "clave-1234"}
OTHER = {"full_name": "Beto Ajeno", "email": "beto.ajeno@example.com", "password": "clave-1234"}
CALLBACK = "/api/v1/microsoft/callback"
LINKED_OK = "http://localhost:5173/usuario?linked=ok"
LINKED_ERROR = "http://localhost:5173/usuario?linked=error"


@pytest.fixture
def graph():
    fake = FakeGraphService()
    app.dependency_overrides[get_graph_service] = lambda: fake
    return fake


@pytest.fixture
def client(api_client, graph):
    api_client.follow_redirects = False
    return api_client


def register(client, db, creds):
    client.post("/api/v1/auth/register", json=creds)
    user = db.scalar(select(User).where(User.email == creds["email"]))
    return user, {"Authorization": f"Bearer {create_access_token(user.id, 'usuario')}"}


@pytest.fixture
def me(client, db):
    return register(client, db, CREDS)


def add_account(db, user, email, active=True, expires_in=timedelta(hours=1)):
    account = LinkedAccount(
        user_id=user.id,
        account_email=email,
        access_token_enc=encrypt("at-viejo") if active else None,
        refresh_token_enc=encrypt("rt-viejo") if active else None,
        token_expires_at=datetime.now(UTC) + expires_in if active else None,
        is_active=active,
    )
    db.add(account)
    db.commit()
    return account


def count(db):
    return db.scalar(select(func.count()).select_from(LinkedAccount))


def test_connect_returns_url(client, me):
    r = client.get("/api/v1/microsoft/connect", headers=me[1])
    assert r.status_code == 200
    assert r.json()["authorization_url"].endswith(f"user={me[0].id}")


def test_connect_requires_token(client):
    assert client.get("/api/v1/microsoft/connect").status_code == 401


def test_connect_with_three_active_is_409(client, me, db):
    for i in range(3):
        add_account(db, me[0], f"c{i}@outlook.com")
    r = client.get("/api/v1/microsoft/connect", headers=me[1])
    assert r.status_code == 409
    assert r.json()["detail"].startswith("Ya tienes 3 cuentas")


def test_callback_creates_account_with_encrypted_tokens(client, me, db):
    r = client.get(CALLBACK, params={"code": "abc", "state": create_state(me[0].id)})
    assert r.status_code in (302, 307)
    assert r.headers["location"] == LINKED_OK
    account = db.scalar(select(LinkedAccount))
    assert account.user_id == me[0].id and account.is_active
    assert account.account_email == "cuenta@outlook.com"
    assert account.access_token_enc != "access-abc"
    assert decrypt(account.access_token_enc) == "access-abc"
    assert decrypt(account.refresh_token_enc) == "refresh-abc"


def callback_error(client, db, **params):
    r = client.get(CALLBACK, params=params)
    assert r.status_code in (302, 307)
    assert r.headers["location"] == LINKED_ERROR
    assert count(db) == 0


def test_callback_invalid_state(client, me, db):
    callback_error(client, db, code="abc", state="basura")


def test_callback_expired_state(client, me, db, monkeypatch):
    monkeypatch.setattr("app.services.microsoft_graph.STATE_MINUTES", -1)
    callback_error(client, db, code="abc", state=create_state(me[0].id))


def test_callback_login_token_as_state(client, me, db):
    callback_error(client, db, code="abc", state=create_access_token(me[0].id, "usuario"))


def test_callback_without_code_or_state(client, me, db):
    callback_error(client, db, error="access_denied", state=create_state(me[0].id))
    callback_error(client, db, code="abc")


def test_callback_unknown_user(client, db):
    callback_error(client, db, code="abc", state=create_state(999999))


def test_callback_graph_error(client, me, db, graph):
    graph.fail_exchange = True
    callback_error(client, db, code="abc", state=create_state(me[0].id))


def test_callback_fourth_account_is_error(client, me, db, graph):
    for i in range(3):
        add_account(db, me[0], f"c{i}@outlook.com")
    r = client.get(CALLBACK, params={"code": "abc", "state": create_state(me[0].id)})
    assert r.headers["location"] == LINKED_ERROR
    assert count(db) == 3


def test_callback_reactivates_inactive_account(client, me, db):
    old = add_account(db, me[0], "cuenta@outlook.com", active=False)
    r = client.get(CALLBACK, params={"code": "abc", "state": create_state(me[0].id)})
    assert r.headers["location"] == LINKED_OK
    db.refresh(old)
    assert count(db) == 1 and old.is_active
    assert decrypt(old.access_token_enc) == "access-abc"


def test_callback_relink_active_with_three_active_is_ok(client, me, db):
    add_account(db, me[0], "cuenta@outlook.com")
    add_account(db, me[0], "b@outlook.com")
    add_account(db, me[0], "c@outlook.com")
    r = client.get(CALLBACK, params={"code": "abc", "state": create_state(me[0].id)})
    assert r.headers["location"] == LINKED_OK
    assert count(db) == 3


def test_reactivating_inactive_with_three_active_is_error(client, me, db):
    add_account(db, me[0], "cuenta@outlook.com", active=False)
    for i in range(3):
        add_account(db, me[0], f"c{i}@outlook.com")
    r = client.get(CALLBACK, params={"code": "abc", "state": create_state(me[0].id)})
    assert r.headers["location"] == LINKED_ERROR


def test_list_only_own_accounts(client, me, db):
    other, _ = register(client, db, OTHER)
    add_account(db, me[0], "a@outlook.com")
    add_account(db, other, "z@outlook.com")
    r = client.get("/api/v1/accounts", headers=me[1])
    assert [a["account_email"] for a in r.json()] == ["a@outlook.com"]
    assert set(r.json()[0]) == {"id", "account_email", "is_active", "created_at"}


def test_delete_foreign_account_is_404(client, me, db):
    other, _ = register(client, db, OTHER)
    foreign = add_account(db, other, "z@outlook.com")
    r = client.delete(f"/api/v1/accounts/{foreign.id}", headers=me[1])
    assert r.status_code == 404
    assert r.json()["detail"] == "Cuenta no encontrada"
    assert client.delete("/api/v1/accounts/999999", headers=me[1]).status_code == 404


def test_delete_own_account_keeps_emails(client, me, db):
    account = add_account(db, me[0], "a@outlook.com")
    email = Email(
        owner_user_id=me[0].id,
        linked_account_id=account.id,
        subject="s",
        body="b",
        original_category="otros",
        predicted_category="otros",
        confidence=0.5,
        is_synced_from_microsoft=True,
        received_at=datetime.now(UTC),
    )
    db.add(email)
    db.commit()
    assert client.delete(f"/api/v1/accounts/{account.id}", headers=me[1]).status_code == 204
    db.refresh(account)
    assert not account.is_active
    assert account.access_token_enc is None and account.refresh_token_enc is None
    assert account.token_expires_at is None
    assert db.get(Email, email.id).linked_account_id == account.id


def test_valid_token_is_not_refreshed(me, db):
    account = add_account(db, me[0], "a@outlook.com")
    fake = FakeGraphService()
    assert AccountService(db).get_valid_access_token(account, fake) == "at-viejo"
    assert fake.refresh_calls == 0


def test_expired_token_is_refreshed_and_saved(me, db):
    account = add_account(db, me[0], "a@outlook.com", expires_in=timedelta(seconds=30))
    old = account.access_token_enc
    fake = FakeGraphService()
    assert AccountService(db).get_valid_access_token(account, fake) == "access-nuevo"
    assert fake.refresh_calls == 1
    assert account.access_token_enc != old
    assert decrypt(account.access_token_enc) == "access-nuevo"
    assert decrypt(account.refresh_token_enc) == "rt-viejo"
    assert account.token_expires_at > datetime.now(UTC) + timedelta(minutes=30)


def test_failed_refresh_deactivates_account(me, db):
    account = add_account(db, me[0], "a@outlook.com", expires_in=timedelta(seconds=-5))
    with pytest.raises(GraphError):
        AccountService(db).get_valid_access_token(account, FakeGraphService(fail_refresh=True))
    db.refresh(account)
    assert not account.is_active
    assert account.access_token_enc is None and account.refresh_token_enc is None


def test_inactive_account_has_no_token(me, db):
    account = add_account(db, me[0], "a@outlook.com", active=False)
    with pytest.raises(GraphError):
        AccountService(db).get_valid_access_token(account, FakeGraphService())
