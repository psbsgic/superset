"""Merge purge-audit pruning and username index heads.

Revision ID: e2f3a1b9c640
Revises: c7f53d184ea2, 88a01c781622
Create Date: 2026-09-15 06:50:00.000000

"""

# revision identifiers, used by Alembic.
revision = "e2f3a1b9c640"
down_revision = ("c7f53d184ea2", "88a01c781622")


def upgrade() -> None:
    """Join both migration branches without changing schema or data."""


def downgrade() -> None:
    """Restore both parent heads without changing schema or data."""
