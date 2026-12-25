"""Preserve MySQL audit ordering and index predecessor lookups.

Revision ID: b8d2f4a6c901
Revises: d7cecc48bd55
Create Date: 2026-08-06 18:00:00.000000

"""

from alembic import op
from sqlalchemy.dialects import mysql
from sqlalchemy.dialects.mysql.base import MySQLDialect

from superset.migrations.shared.utils import create_index, drop_index

# revision identifiers, used by Alembic.
revision: str = "b8d2f4a6c901"
down_revision: str = "d7cecc48bd55"

_INDEX_NAME: str = "ix_purge_audit_log_retention_predecessor"


def _set_mysql_created_on_precision() -> None:
    """Set fractional-second precision where plain DATETIME drops it."""
    if isinstance(op.get_bind().dialect, MySQLDialect):
        op.alter_column(
            "purge_audit_log",
            "created_on",
            existing_type=mysql.DATETIME(fsp=0),
            type_=mysql.DATETIME(fsp=6),
            existing_nullable=False,
        )


def upgrade() -> None:
    _set_mysql_created_on_precision()
    create_index(
        "purge_audit_log",
        _INDEX_NAME,
        ["entity_uuid", "entity_type", "trigger", "created_on"],
    )


def downgrade() -> None:
    # MySQL DATETIME(6) is backward-compatible with the prior application.
    # Keep the expanded precision so rollback never truncates audit ordering
    # evidence written after upgrade.
    drop_index("purge_audit_log", _INDEX_NAME)
