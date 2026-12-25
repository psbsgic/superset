
from __future__ import annotations

from superset.mcp_service.utils.sanitization import (
    escape_like as escape_like,
)


def _is_uuid(value: str) -> bool:
    """Check if a string is a valid UUID."""
    import uuid

    try:
        uuid.UUID(value)
        return True
    except ValueError:
        return False
