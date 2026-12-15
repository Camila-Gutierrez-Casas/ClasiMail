import re
from pathlib import Path

import pytest
from sqlalchemy import inspect, select

from app.deps import get_classifier
from app.main import app
from app.ml.categories import CATEGORIES
from app.ml.classifier import Classifier
from app.models import Email, User

MINI = Path(__file__).parent / "fixtures" / "mini_dataset.csv"
CREDS = {"full_name": "Eva Prueba", "email": "eva.clasifica@example.com", "password": "clave-1234"}
URL = "/api/v1/emails/classify"
PAYLOAD = {"subject": "Cita medica", "body": "laboratorio del doctor", "sender": "a@example.com"}


@pytest.fixture(scope="module")
def trained(tmp_path_factory):
    clf = Classifier(tmp_path_factory.mktemp("artifacts"), MINI)
    clf.ensure_model_artifacts()
    return clf


@pytest.fixture
def client(api_client, trained):
    app.dependency_overrides[get_classifier] = lambda: trained  # api_client ya limpia todo
    return api_client


@pytest.fixture
def auth(client):
    client.post("/api/v1/auth/register", json=CREDS)
    token = client.post("/api/v1/auth/login", json=CREDS).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_classify_saves_email(client, auth, db):
    r = client.post(URL, json=PAYLOAD, headers=auth)
    assert r.status_code == 201
    body = r.json()
    assert body["email"]["predicted_category"] in CATEGORIES
    assert 0 <= body["email"]["confidence"] <= 1
    assert re.fullmatch(r"\d{8}T\d{6}", body["model_version"])
    row = db.scalar(select(Email).where(Email.id == body["email"]["id"]))
    assert row.linked_account_id is None
    assert row.is_synced_from_microsoft is False
    assert row.original_category == row.predicted_category
    assert row.was_corrected is False
    assert row.owner_user_id == db.scalar(select(User.id).where(User.email == CREDS["email"]))


def test_classify_without_token(client):
    assert client.post(URL, json=PAYLOAD).status_code == 401


@pytest.mark.parametrize("field", ["subject", "body"])
def test_classify_blank_field(client, auth, field):
    assert client.post(URL, json={**PAYLOAD, field: "   "}, headers=auth).status_code == 422


def test_emails_indexes_and_unique(db):
    insp = inspect(db.connection())
    index_cols = {tuple(i["column_names"]) for i in insp.get_indexes("emails")}
    assert ("owner_user_id", "predicted_category") in index_cols
    assert ("owner_user_id", "received_at") in index_cols
    unique = [u["column_names"] for u in insp.get_unique_constraints("emails")]
    assert ["linked_account_id", "graph_message_id"] in unique
