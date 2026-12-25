"""migrate_compare_chart_to_echarts

Revision ID: 88360afb61ed
Revises: d4e5f6a7b8c9
Create Date: 2026-07-02 21:30:00.000000

"""

from alembic import op
from sqlalchemy import text
from sqlalchemy.dialects.mysql.base import MySQLDialect

from superset import db
from superset.migrations.shared.migrate_viz import MigrateCompareChart

# revision identifiers, used by Alembic.
revision = "88360afb61ed"
down_revision = "d4e5f6a7b8c9"


def upgrade() -> None:
    bind = op.get_bind()

    # Ensure `slice.params` and `slice.query_context` in MySQL is MEDIUMTEXT
    # before migration, as the migration will save a duplicate form_data backup
    # which may significantly increase the size of these fields.
    if isinstance(bind.dialect, MySQLDialect):
        # If the columns are already MEDIUMTEXT, this is a no-op
        op.execute(text("ALTER TABLE slices MODIFY params MEDIUMTEXT"))
        op.execute(text("ALTER TABLE slices MODIFY query_context MEDIUMTEXT"))

    session = db.Session(bind=bind)
    MigrateCompareChart.upgrade(session)


def downgrade() -> None:
    bind = op.get_bind()
    session = db.Session(bind=bind)
    MigrateCompareChart.downgrade(session)
