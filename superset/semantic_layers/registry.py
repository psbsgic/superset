
from __future__ import annotations

from typing import Any

from superset_core.semantic_layers.layer import SemanticLayer

registry: dict[str, type[SemanticLayer[Any, Any]]] = {}
