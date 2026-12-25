
"""Shared helpers for dataset MCP tools."""

from typing import Any

from superset.mcp_service.utils import _is_uuid

SQL_DATASET_SOURCE_GUIDANCE: str = (
    "This tool supports SQL datasets only. For semantic views, discover sources "
    "with list_semantic_views, then selected-view metrics with list_metrics "
    "and query with get_table."
)


def resolve_dataset(
    identifier: int | str, eager_options: list[Any] | None = None
) -> Any | None:
    """Resolve a dataset by int ID or UUID string.

    Replicates the identifier resolution logic from ModelGetInfoCore._find_object().
    """
    from superset.daos.dataset import DatasetDAO

    opts = eager_options or None

    if isinstance(identifier, int):
        return DatasetDAO.find_by_id(identifier, query_options=opts)

    # Try parsing as int
    try:
        id_val = int(identifier)
        return DatasetDAO.find_by_id(id_val, query_options=opts)
    except (ValueError, TypeError):
        pass

    # Try UUID
    if _is_uuid(str(identifier)):
        return DatasetDAO.find_by_id(identifier, id_column="uuid", query_options=opts)

    return None
