"""Add deleted_at column and index to slices for soft-delete.

Adds a nullable ``deleted_at`` column and an index on it to the
``slices`` table to support soft deletion of charts. Companion to
the ``SoftDeleteMixin`` infrastructure shipped in PR #39977.

Revision ID: 7c4a8d09ca37
Revises: b4a3f2e1d0c9
Create Date: 2026-05-08 12:00:00.000000
"""

from sqlalchemy import Column, DateTime

from superset.migrations.shared.utils import (
    add_columns,
    create_index,
    drop_columns,
    drop_index,
)

# revision identifiers, used by Alembic.
revision = "7c4a8d09ca37"
down_revision = "b4a3f2e1d0c9"

TABLE_NAME = "slices"
INDEX_NAME = f"ix_{TABLE_NAME}_deleted_at"


def upgrade() -> None:
    add_columns(TABLE_NAME, Column("deleted_at", DateTime(), nullable=True))
    create_index(TABLE_NAME, INDEX_NAME, ["deleted_at"])


def downgrade() -> None:
    drop_index(TABLE_NAME, INDEX_NAME)
    drop_columns(TABLE_NAME, "deleted_at")
