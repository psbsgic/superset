from collections.abc import Mapping
from typing import Any


def is_tree_query_mode(form_data: Mapping[str, Any] | None) -> bool:
    """Identify the Tree query mode of an AG Grid table."""
    return bool(
        form_data
        and form_data.get("viz_type") == "ag-grid-table"
        and form_data.get("query_mode") == "tree"
    )
