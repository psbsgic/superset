
"""
Shared helpers for the Dashboard V2 widget-control MCP tools.

Kept separate from the decorated tool modules so the pure logic is importable
and unit-testable without going through the MCP layer (mirrors the
``get_chart_type_schema`` ``_impl`` pattern).
"""

from __future__ import annotations

from typing import Any

from superset_core.widgets import Widget

from superset.widgets.registry import registry


def valid_widget_types() -> list[str]:
    return sorted(cls.widget_type for cls in registry.values())


def unknown_widget_type_error(widget_type: str) -> dict[str, Any]:
    """Structured error for an unknown widget type (mirrors the chart tools)."""
    return {
        "error": {
            "error_type": "invalid_widget_type",
            "message": f"Unknown widget type: {widget_type!r}",
            "suggestions": [
                "Call list_widget_types to see the available types.",
            ],
        },
        "valid_widget_types": valid_widget_types(),
    }


def resolve_widget(widget_type: str) -> type[Widget] | None:
    return registry.get(widget_type)


def unknown_node_error(node_id: str) -> dict[str, Any]:
    """Structured error for a node id absent from the widget-node store
    (mirrors ``unknown_widget_type_error``)."""
    return {
        "error": {
            "error_type": "unknown_node",
            "message": f"Unknown widget node: {node_id!r}",
            "suggestions": [
                "The node id must already exist in the widget-node store; "
                "this tool does not create nodes.",
            ],
        }
    }
