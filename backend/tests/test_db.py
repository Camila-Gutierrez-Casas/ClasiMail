import pytest
from sqlalchemy import text

from app import db as db_module


@pytest.fixture(scope="module")
def isolation_table(db_engine):
    with db_engine.begin() as conn:
        conn.execute(text("CREATE TABLE IF NOT EXISTS isolation_check (id int)"))
    yield
    with db_engine.begin() as conn:
        conn.execute(text("DROP TABLE IF EXISTS isolation_check"))


def _count(db):
    return db.execute(text("SELECT count(*) FROM isolation_check")).scalar()


def test_insert_inside_test(db, isolation_table):
    assert _count(db) == 0
    db.execute(text("INSERT INTO isolation_check VALUES (1)"))
    db.commit()  # el commit solo libera el savepoint
    assert _count(db) == 1


def test_rollback_isolates_tests(db, isolation_table):
    assert _count(db) == 0


def test_get_db_closes_session(monkeypatch):
    class FakeSession:
        closed = False

        def close(self):
            self.closed = True

    fake = FakeSession()
    monkeypatch.setattr(db_module, "SessionLocal", lambda: fake)

    gen = db_module.get_db()
    assert next(gen) is fake
    assert not fake.closed
    gen.close()
    assert fake.closed
