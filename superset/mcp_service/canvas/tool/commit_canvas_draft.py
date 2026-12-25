"""MCP tool: commit_canvas_draft"""

from __future__ import annotations

from typing import Any

from superset_core.mcp.decorators import tool, ToolAnnotations

from superset.commands.canvas.draft import CommitCanvasDraftCommand, load_draft
from superset.daos.canvas import CanvasDAO
from superset.mcp_service.canvas.schemas import CanvasDraftResponse
from superset.mcp_service.canvas.tool.canvas_draft_common import error_result
from superset.mcp_service.canvas.tool.canvas_ops_common import absolute_url


def _commit_canvas_draft_impl(token: str, revision: int) -> dict[str, Any]:
    try:
        draft = load_draft(token)
        result = CommitCanvasDraftCommand(token, revision).run()
    except Exception as ex:  # pylint: disable=broad-except
        if (error := error_result(ex)) is None:
            raise
        return error
    canvas = CanvasDAO.find_by_id(draft.canvas_id)
    return {
        "canvas_id": draft.canvas_id,
        "url": absolute_url(canvas.url) if canvas else None,
        "canvas_revision": result.revision,
    }


@tool(
    tags=["mutate"],
    class_permission_name="Canvas",
    method_permission_name="write",
    annotations=ToolAnnotations(
        title="Publish a canvas draft",
        readOnlyHint=False,
        destructiveHint=True,
        idempotentHint=False,
        openWorldHint=False,
    ),
)
def commit_canvas_draft(token: str, revision: int) -> CanvasDraftResponse:
    """Publish a canvas draft and delete it. Call this only when the person
    asks to publish. On ``CanvasRevisionConflict`` or ``WidgetRevisionConflict``,
    start a fresh draft; on ``DraftRevisionConflict``, reload the draft.

    Returns the canvas ``url`` and ``canvas_revision`` observed by the command.
    An empty draft (one with no accepted operations) closes without a published
    write or revision increment, even if the canvas changed.

    A mutating commit returns the ``error_type`` ``CanvasRevisionConflict`` if
    the canvas changed, or ``WidgetRevisionConflict`` if a shared widget
    changed. Widget conflicts can have ``canvas_changed=false``.
    ``DraftUnavailable`` means the token cannot be used. No conflict publishes
    partial changes.
    """
    return CanvasDraftResponse.model_validate(
        _commit_canvas_draft_impl(token, revision)
    )
