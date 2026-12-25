"""
In-memory registry of Dashboard V2 widgets, keyed by widget type.

The public contract (``Widget`` base class + ``@widget`` decorator) lives in
``superset_core.widgets`` so extensions can register widgets the same way
built-ins do. This module holds only the host-side registry the concrete
decorator writes into (see
``superset.core.api.core_api_injection.inject_widget_implementations``),
mirroring ``superset.semantic_layers.registry``.
"""

from __future__ import annotations

from superset_core.widgets.base import Widget

registry: dict[str, type[Widget]] = {}
