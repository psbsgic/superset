"""MCP tool: create_canvas_draft"""

from __future__ import annotations

from typing import Any

from superset_core.mcp.decorators import tool, ToolAnnotations

from superset.commands.canvas.draft import CreateCanvasDraftCommand
from superset.mcp_service.canvas.schemas import CanvasDraftResponse
from superset.mcp_service.canvas.tool.canvas_draft_common import describe, error_result


def _create_canvas_draft_impl(canvas_id: int | str) -> dict[str, Any]:
    try:
        draft = CreateCanvasDraftCommand(canvas_id).run()
    except Exception as ex:  # pylint: disable=broad-except
        if (result := error_result(ex)) is None:
            raise
        return result
    return {"token": draft.token, **describe(draft, include_definition=False)}


@tool(
    tags=["mutate"],
    class_permission_name="Canvas",
    method_permission_name="write",
    annotations=ToolAnnotations(
        title="Start a canvas draft",
        readOnlyHint=False,
        destructiveHint=False,
        idempotentHint=False,
        openWorldHint=False,
    ),
)
def create_canvas_draft(canvas_id: int | str) -> CanvasDraftResponse:
    """Every canvas content change goes through a draft, published only when
    the user explicitly asks. Start one by canvas id or UUID and give the user
    its review URL. Edit with ``apply_canvas_draft_ops``. Publish with
    ``commit_canvas_draft``, if available; otherwise the user publishes in the
    UI.
    """
    return CanvasDraftResponse.model_validate(_create_canvas_draft_impl(canvas_id))
