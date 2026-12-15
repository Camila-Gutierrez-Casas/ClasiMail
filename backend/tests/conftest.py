import os
from pathlib import Path

# Antes de importar la app: los tests no dependen de un .env real.
os.environ["FRONTEND_URL"] = "http://localhost:5173"
os.environ["JWT_SECRET"] = "test-secret-no-usar-en-produccion-0123456789"
# Clave Fernet de prueba
os.environ["TOKEN_ENCRYPTION_KEY"] = "MDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDA="
os.environ["MS_CLIENT_ID"] = "test-client-id"
os.environ["MS_CLIENT_SECRET"] = "test-client-secret"
os.environ["MS_TENANT"] = "common"
os.environ["MS_REDIRECT_URI"] = "http://localhost:8000/api/v1/microsoft/callback"

import pytest  # noqa: E402
from alembic.config import Config  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine, text  # noqa: E402
from sqlalchemy.engine import make_url  # noqa: E402
from sqlalchemy.exc import OperationalError  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from alembic import command  # noqa: E402
from app.config import settings  # noqa: E402
from app.db import get_db  # noqa: E402
from app.main import app  # noqa: E402

TEST_DB = "clasimail_test"


def alembic_config(url) -> Config:
    """Config de Alembic apuntando a la base de tests."""
    cfg = Config(str(Path(__file__).parent.parent / "alembic.ini"))
    cfg.attributes["db_url"] = url.render_as_string(hide_password=False)
    return cfg


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture(scope="session")
def db_engine():
    if not settings.DATABASE_URL:
        pytest.skip("DATABASE_URL no está definida: se omiten los tests con base de datos")
    url = make_url(settings.DATABASE_URL)
    try:
        admin = create_engine(url.set(database="postgres"), isolation_level="AUTOCOMMIT")
        with admin.connect() as conn:
            exists = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :n"), {"n": TEST_DB}
            ).scalar()
            if not exists:
                conn.execute(text(f'CREATE DATABASE "{TEST_DB}"'))
        admin.dispose()
    except OperationalError as exc:
        pytest.skip(f"PostgreSQL no responde ({type(exc).__name__}): se omiten los tests con BD")
    test_url = url.set(database=TEST_DB)
    engine = create_engine(test_url)
    # El esquema sale de las migraciones, no de create_all, para que no se desvíen.
    with engine.begin() as conn:
        conn.execute(text("DROP SCHEMA public CASCADE"))
        conn.execute(text("CREATE SCHEMA public"))
    command.upgrade(alembic_config(test_url), "head")
    yield engine
    engine.dispose()


@pytest.fixture
def db(db_engine):
    """Sesión por test: todo lo escrito se deshace al terminar."""
    connection = db_engine.connect()
    transaction = connection.begin()
    session = Session(bind=connection, join_transaction_mode="create_savepoint")
    yield session
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def api_client(db):
    """Cliente cuyos endpoints usan la sesión de test (se deshace al terminar)."""
    app.dependency_overrides[get_db] = lambda: db
    yield TestClient(app)
    app.dependency_overrides.clear()
