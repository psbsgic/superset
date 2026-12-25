"""Add an index on version_transaction.issued_at.

The version-history retention prune selects candidates using
``issued_at < cutoff`` and returns them in primary-key order. PostgreSQL 17
and MySQL 8 planner checks with 500,000 transactions showed that the primary
key remains optimal when expired rows exist near the low-id end. When no rows
meet the cutoff, however, the primary-key plan scans the entire table. Both
engines choose this index for that case, reducing it to an empty range scan,
while retaining the primary-key plan for a populated backlog.

Revision ID: d3b9a1f6c204
Revises: e5f6a7b8c9d0
Create Date: 2026-07-27 10:00:00.000000
"""

from superset.migrations.shared.utils import create_index, drop_index

revision: str = "d3b9a1f6c204"
down_revision: str = "e5f6a7b8c9d0"

INDEX_NAME: str = "ix_version_transaction_issued_at"
TABLE_NAME: str = "version_transaction"


def upgrade() -> None:
    """Create the retention cutoff index if it does not exist."""
    create_index(TABLE_NAME, INDEX_NAME, ["issued_at"], unique=False)


def downgrade() -> None:
    """Remove the retention cutoff index."""
    drop_index(TABLE_NAME, INDEX_NAME)
