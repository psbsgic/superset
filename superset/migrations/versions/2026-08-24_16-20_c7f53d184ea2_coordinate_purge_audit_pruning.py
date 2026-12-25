"""Coordinate purge-audit writes with pruning.

Revision ID: c7f53d184ea2
Revises: a6c21e5b4d93
Create Date: 2026-08-24 16:20:00.000000

"""

from uuid import UUID

import sqlalchemy as sa
from alembic import op
from sqlalchemy_utils import UUIDType

from superset.migrations.shared.utils import create_table, drop_table

revision: str = "c7f53d184ea2"
down_revision: str = "a6c21e5b4d93"

_TABLE_NAME: str = "purge_audit_coordination"
_SENTINEL_ID: UUID = UUID("a9d42a96-60ba-4bbc-b8e3-f01066f325a1")


def upgrade() -> None:
    """Create and seed the singleton audit/pruning coordination row."""
    create_table(
        _TABLE_NAME,
        sa.Column("id", UUIDType(binary=True), primary_key=True),
        sa.Column("lock_version", sa.Integer(), nullable=False),
    )
    coordination_table: sa.TableClause = sa.table(
        _TABLE_NAME,
        sa.column("id", UUIDType(binary=True)),
        sa.column("lock_version", sa.Integer()),
    )
    op.bulk_insert(
        coordination_table,
        [{"id": _SENTINEL_ID, "lock_version": 0}],
    )


def downgrade() -> None:
    """Remove the audit/pruning coordination row and table."""
    drop_table(_TABLE_NAME)
