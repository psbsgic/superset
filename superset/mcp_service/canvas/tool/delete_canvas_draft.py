"""MCP tool: delete_canvas_draft"""

from __future__ import annotations

from typing import Any

from superset_core.mcp.decorators import tool, ToolAnnotations

from superset.commands.canvas.draft import DeleteCanvasDraftCommand
from superset.mcp_service.canvas.schemas import CanvasDraftResponse
from superset.mcp_service.canvas.tool.canvas_draft_common import error_result
from superset.mcp_service.canvas.tool.canvas_ops_common import absolute_url


def _delete_canvas_draft_impl(token: str) -> dict[str, Any]:
    try:
        draft = DeleteCanvasDraftCommand(token).run()
    except Exception as ex:  # pylint: disable=broad-except
        if (result := error_result(ex)) is None:
            raise
        return result
    return {
        "canvas_id": draft.canvas_id,
        "url": absolute_url(draft.canvas.url),
    }


@tool(
    tags=["mutate"],
    class_permission_name="Canvas",
    method_permission_name="write",
    annotations=ToolAnnotations(
        title="Discard a canvas draft",
        readOnlyHint=False,
        destructiveHint=True,
        idempotentHint=False,
        openWorldHint=False,
    ),
)
def delete_canvas_draft(token: str) -> CanvasDraftResponse:
    """Discard a canvas draft and its unpublished changes."""
    return CanvasDraftResponse.model_validate(_delete_canvas_draft_impl(token))
