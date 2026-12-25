
"""Tests for MCP schema discovery helpers."""

from superset.mcp_service.common.schema_discovery import (
    CHART_EXTRA_COLUMNS,
    ColumnMetadata,
    get_columns_from_model,
)
from superset.models.slice import Slice


def test_get_columns_from_model_excludes_matching_extra_columns():
    columns = get_columns_from_model(
        Slice,
        default_columns=["id"],
        extra_columns={
            "editors": ColumnMetadata(**CHART_EXTRA_COLUMNS["editors"].model_dump()),
            "url": ColumnMetadata(**CHART_EXTRA_COLUMNS["url"].model_dump()),
        },
        exclude_columns={"editors"},
    )

    column_names = {column.name for column in columns}

    assert "id" in column_names
    assert "url" in column_names
    assert "editors" not in column_names
