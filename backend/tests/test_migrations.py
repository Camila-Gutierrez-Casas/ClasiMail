from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext

from alembic import command
from app import models  # noqa: F401
from app.db import Base
from tests.conftest import alembic_config


def test_downgrade_y_upgrade(db_engine):
    cfg = alembic_config(db_engine.url)
    command.downgrade(cfg, "-1")
    command.upgrade(cfg, "head")


def test_modelos_coinciden_con_migraciones(db_engine):
    with db_engine.connect() as conn:
        diff = compare_metadata(MigrationContext.configure(conn), Base.metadata)
    assert diff == []
