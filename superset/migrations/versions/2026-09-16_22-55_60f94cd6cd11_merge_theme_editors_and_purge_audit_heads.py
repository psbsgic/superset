"""Merge theme editors and purge audit heads.

Revision ID: 60f94cd6cd11
Revises: 0884f655c0a6, e2f3a1b9c640
Create Date: 2026-09-16 22:55:39.000000

"""

# revision identifiers, used by Alembic.
revision = "60f94cd6cd11"
down_revision = ("0884f655c0a6", "e2f3a1b9c640")


def upgrade() -> None:
    """Join both migration branches without changing schema or data."""


def downgrade() -> None:
    """Restore both parent heads without changing schema or data."""
