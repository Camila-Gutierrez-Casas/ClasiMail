import os

# Antes de importar la app: los tests no dependen de un .env real.
os.environ["FRONTEND_URL"] = "http://localhost:5173"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine, text  # noqa: E402
from sqlalchemy.engine import make_url  # noqa: E402
from sqlalchemy.exc import OperationalError  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from app.config import settings  # noqa: E402
from app.db import Base  # noqa: E402
from app.main import app  # noqa: E402

TEST_DB = "clasimail_test"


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
    engine = create_engine(url.set(database=TEST_DB))
    Base.metadata.create_all(engine)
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
