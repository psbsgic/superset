"""Tests for the version-transaction retention index migration."""

from importlib import import_module
from types import ModuleType

import pytest
from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import (
    Column,
    create_engine,
    DateTime,
    inspect,
    Integer,
    MetaData,
    Table,
)
from sqlalchemy.engine import Engine

migration: ModuleType = import_module(
    "superset.migrations.versions."
    "2026-07-27_10-00_d3b9a1f6c204_version_transaction_issued_at_index"
)


@pytest.fixture
def engine() -> Engine:
    """Create a minimal pre-migration version_transaction table."""
    engine = create_engine("sqlite:///:memory:")
    metadata = MetaData()
    Table(
        migration.TABLE_NAME,
        metadata,
        Column("id", Integer, primary_key=True),
        Column("issued_at", DateTime, nullable=False),
    )
    metadata.create_all(engine)
    return engine


def _indexes(engine: Engine) -> dict[str, list[str]]:
    return {
        index["name"]: index["column_names"]
        for index in inspect(engine).get_indexes(migration.TABLE_NAME)
    }


def test_upgrade_creates_issued_at_index(engine: Engine) -> None:
    with engine.begin() as connection:
        context = MigrationContext.configure(connection)
        with Operations.context(context):
            migration.upgrade()

    assert _indexes(engine)[migration.INDEX_NAME] == ["issued_at"]


def test_downgrade_drops_issued_at_index(engine: Engine) -> None:
    with engine.begin() as connection:
        context = MigrationContext.configure(connection)
        with Operations.context(context):
            migration.upgrade()
            migration.downgrade()

    assert migration.INDEX_NAME not in _indexes(engine)


def test_upgrade_is_idempotent(engine: Engine) -> None:
    with engine.begin() as connection:
        context = MigrationContext.configure(connection)
        with Operations.context(context):
            migration.upgrade()
            migration.upgrade()

    assert _indexes(engine)[migration.INDEX_NAME] == ["issued_at"]
