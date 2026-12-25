
"""
Host implementations for extension storage APIs.

This module provides concrete implementations that are injected into
superset_core.extensions.storage at startup.
"""

from superset.extensions.storage.ephemeral import (  # noqa: F401
    EphemeralState,
    SharedEphemeralStateAccessor,
)
