"""RBAC constants for the realtime websocket notification transport."""

from __future__ import annotations

REALTIME_NOTIFICATION_PERMISSION = "can_read"
REALTIME_NOTIFICATION_RESOURCE = "Realtime"
REALTIME_NOTIFICATION_JWT_AUDIENCE = "superset-websocket"
REALTIME_NOTIFICATION_JWT_ISSUER = "superset"


def can_access_realtime_notifications() -> bool:
    """Return whether the current principal may receive websocket notifications."""
    from superset import security_manager

    return security_manager.can_access(
        REALTIME_NOTIFICATION_PERMISSION,
        REALTIME_NOTIFICATION_RESOURCE,
    )
