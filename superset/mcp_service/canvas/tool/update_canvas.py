
"""MCP tool: update_canvas"""

from __future__ import annotations

from typing import Any

from marshmallow import ValidationError
from superset_core.mcp.decorators import tool, ToolAnnotations

from superset.canvas.schemas import CanvasPutSchema
from superset.commands.canvas.exceptions import (
    CanvasForbiddenError,
    CanvasInvalidError,
    CanvasNotFoundError,
)
from superset.commands.canvas.update import UpdateCanvasCommand
from superset.daos.canvas import CanvasDAO
from superset.mcp_service.canvas.schemas import CanvasWriteResponse
from superset.mcp_service.canvas.tool.canvas_ops_common import absolute_url


def _update_canvas_impl(
    canvas_id: int | str, changes: dict[str, Any]
) -> dict[str, Any]:
    if not changes:
        return {"error": "Nothing to update", "error_type": "ValidationError"}
    canvas = CanvasDAO.find_by_id_or_uuid(str(canvas_id))
    if canvas is None:
        return {
            "error": f"Canvas {canvas_id} not found, or no access to it",
            "error_type": "CanvasNotFoundError",
        }
    try:
        updated = UpdateCanvasCommand(canvas.id, CanvasPutSchema().load(changes)).run()
    except ValidationError as ex:
        return {
            "error": "Invalid canvas",
            "error_type": "ValidationError",
            "errors": ex.messages,
        }
    except CanvasInvalidError as ex:
        return {
            "error": "Invalid canvas",
            "error_type": "ValidationError",
            "errors": ex.normalized_messages(),
        }
    except CanvasNotFoundError:
        return {
            "error": f"Canvas {canvas_id} not found, or no access to it",
            "error_type": "CanvasNotFoundError",
        }
    except CanvasForbiddenError:
        return {
            "error": "Only the canvas' editors can change it",
            "error_type": "CanvasForbiddenError",
        }
    return {
        "id": updated.id,
        "url": absolute_url(updated.url),
        "revision": updated.revision,
    }


@tool(
    tags=["mutate"],
    class_permission_name="Canvas",
    method_permission_name="write",
    annotations=ToolAnnotations(
        title="Update a canvas' details",
        readOnlyHint=False,
        destructiveHint=False,
        idempotentHint=False,
        openWorldHint=False,
    ),
)
def update_canvas(
    canvas_id: int | str,
    title: str | None = None,
    slug: str | None = None,
    description: str | None = None,
) -> CanvasWriteResponse:
    """Change a canvas' title, slug or description (by id or UUID). Its
    contents change only through a draft (``create_canvas_draft``).
    """
    changes = {
        key: value
        for key, value in {
            "title": title,
            "slug": slug,
            "description": description,
        }.items()
        if value is not None
    }
    return CanvasWriteResponse.model_validate(_update_canvas_impl(canvas_id, changes))
