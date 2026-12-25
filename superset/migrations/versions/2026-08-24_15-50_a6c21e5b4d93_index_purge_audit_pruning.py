"""Index purge-audit pruning predicates.

Revision ID: a6c21e5b4d93
Revises: 7e2c9a4f1b83
Create Date: 2026-08-24 15:50:00.000000

"""

from superset.migrations.shared.utils import create_index, drop_index

# revision identifiers, used by Alembic.
revision: str = "a6c21e5b4d93"
down_revision: str = "7e2c9a4f1b83"

_TABLE_NAME: str = "purge_audit_log"
_INDEX_NAME: str = "ix_purge_audit_log_pruning"


def upgrade() -> None:
    """Add an index matching recurring pruning access patterns."""
    create_index(
        _TABLE_NAME,
        _INDEX_NAME,
        ["status", "entity_type", "entity_uuid", "created_on"],
    )


def downgrade() -> None:
    """Remove the purge-audit pruning index."""
    drop_index(_TABLE_NAME, _INDEX_NAME)
