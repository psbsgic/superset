"""add guest_token_revoked_before to embedded_dashboards

Revision ID: c8d2e3f4a5b6
Revises: 31dae2559c05
Create Date: 2026-06-01 00:10:00.000000

"""

import sqlalchemy as sa

from superset.migrations.shared.utils import add_columns, drop_columns

# revision identifiers, used by Alembic.
revision = "c8d2e3f4a5b6"
down_revision = "31dae2559c05"


def upgrade():
    # Epoch seconds; guest tokens for this embedded dashboard issued (iat)
    # before this value are rejected. NULL = no revocation.
    add_columns(
        "embedded_dashboards",
        sa.Column("guest_token_revoked_before", sa.Integer(), nullable=True),
    )


def downgrade():
    drop_columns("embedded_dashboards", "guest_token_revoked_before")
