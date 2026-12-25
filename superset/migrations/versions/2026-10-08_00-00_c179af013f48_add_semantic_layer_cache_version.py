
"""Add a transactionally rotated semantic-layer cache generation.

Revision ID: c179af013f48
Revises: e4a7c2b9d1f3
"""

import sqlalchemy as sa

from superset.migrations.shared.utils import add_columns, drop_columns

revision: str = "c179af013f48"
down_revision: str = "e4a7c2b9d1f3"


def upgrade() -> None:
    """Initialize existing and newly inserted layers at generation zero."""
    add_columns(
        "semantic_layers",
        sa.Column("cache_version", sa.Integer(), nullable=False, server_default="0"),
    )


def downgrade() -> None:
    """Remove only the cache generation."""
    drop_columns("semantic_layers", "cache_version")
