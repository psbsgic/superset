"""
Where the canvas looks up widget types and persisted widgets.

Widget types come from the registry, which built-ins and extensions register
into with ``@widget``; widget entities through a ``WidgetResolver``.
"""

from __future__ import annotations

from collections.abc import Mapping

from superset_core.canvas import WidgetResolver
from superset_core.widgets import Widget

WidgetTypes = Mapping[str, type[Widget]]


def get_widget_types() -> WidgetTypes:
    from superset.widgets.registry import registry

    return registry


_resolver: WidgetResolver | None = None


def set_widget_resolver(resolver: WidgetResolver | None) -> None:
    global _resolver
    _resolver = resolver


def get_widget_resolver() -> WidgetResolver:
    """The configured resolver, by default the ``widgets`` table."""
    if _resolver is not None:
        return _resolver
    from superset.canvas.widgets import DatabaseWidgetResolver

    return DatabaseWidgetResolver()
