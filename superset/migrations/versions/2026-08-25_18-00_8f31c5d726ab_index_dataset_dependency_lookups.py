"""Index dataset dependency lookups.

Revision ID: 8f31c5d726ab
Revises: 39097d124752
Create Date: 2026-08-25 18:00:00.000000

"""

from superset.migrations.shared.utils import create_index, drop_index

revision: str = "8f31c5d726ab"
down_revision: str = "39097d124752"

_SLICE_DATASOURCE_INDEX: str = "ix_slices_datasource_type_datasource_id"
_DASHBOARD_SLICE_INDEX: str = "ix_dashboard_slices_slice_id"


def upgrade() -> None:
    """Add indexes supporting dataset impact collection."""
    create_index(
        "slices",
        _SLICE_DATASOURCE_INDEX,
        ["datasource_type", "datasource_id"],
    )
    create_index(
        "dashboard_slices",
        _DASHBOARD_SLICE_INDEX,
        ["slice_id"],
    )


def downgrade() -> None:
    """Remove dataset impact lookup indexes."""
    drop_index("dashboard_slices", _DASHBOARD_SLICE_INDEX)
    drop_index("slices", _SLICE_DATASOURCE_INDEX)
