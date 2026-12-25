
"""MCP tool: list_canvases"""

from __future__ import annotations

from typing import Any

from superset_core.mcp.decorators import tool, ToolAnnotations

from superset.daos.canvas import CanvasDAO
from superset.mcp_service.canvas.schemas import ListCanvasesResponse
from superset.mcp_service.canvas.tool.canvas_ops_common import absolute_url


def _list_canvases_impl(
    search: str | None, page: int, page_size: int
) -> dict[str, Any]:
    canvases, count = CanvasDAO.list(
        search=search or None,
        search_columns=["title", "slug", "description"],
        order_column="changed_on",
        order_direction="desc",
        page=max(page - 1, 0),
        page_size=min(max(page_size, 1), 100),
    )
    return {
        "count": count,
        "canvases": [
            {
                "id": canvas.id,
                "title": canvas.title,
                "slug": canvas.slug,
                "url": absolute_url(canvas.url),
                "revision": canvas.revision,
                "description": canvas.description,
                "changed_on": canvas.changed_on.isoformat()
                if canvas.changed_on
                else None,
            }
            for canvas in canvases
        ],
    }


@tool(
    tags=["discovery"],
    class_permission_name="Canvas",
    annotations=ToolAnnotations(
        title="List canvases",
        readOnlyHint=True,
        destructiveHint=False,
        openWorldHint=False,
    ),
)
def list_canvases(
    search: str | None = None, page: int = 1, page_size: int = 25
) -> ListCanvasesResponse:
    """List the canvases you can view, most recently changed first.

    ``search`` matches the title, slug or description. ``page`` is 1-based.
    Read one with ``get_canvas``; change one in a draft
    (``create_canvas_draft``).
    """
    return ListCanvasesResponse.model_validate(
        _list_canvases_impl(search, page, page_size)
    )
