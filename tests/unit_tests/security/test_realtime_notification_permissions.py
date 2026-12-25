
from unittest.mock import MagicMock

from superset.security.manager import SupersetSecurityManager
from superset.websocket.permissions import (
    REALTIME_NOTIFICATION_PERMISSION,
    REALTIME_NOTIFICATION_RESOURCE,
)


def test_realtime_notification_permission_registered(
    app_context: None,
) -> None:
    from superset.extensions import appbuilder

    sm = SupersetSecurityManager(appbuilder)
    sm.add_permission_view_menu = MagicMock()

    sm.create_custom_permissions()

    calls = [
        (mock_call.args[0], mock_call.args[1])
        for mock_call in sm.add_permission_view_menu.call_args_list
    ]
    assert (REALTIME_NOTIFICATION_PERMISSION, REALTIME_NOTIFICATION_RESOURCE) in calls


def test_realtime_notification_permission_is_available_to_gamma(
    app_context: None,
) -> None:
    from superset.extensions import appbuilder

    sm = SupersetSecurityManager(appbuilder)
    pvm = MagicMock()
    pvm.permission.name = REALTIME_NOTIFICATION_PERMISSION
    pvm.view_menu.name = REALTIME_NOTIFICATION_RESOURCE

    assert sm._is_gamma_pvm(pvm) is True


def test_realtime_notification_permission_is_not_builtin_public() -> None:
    assert (
        REALTIME_NOTIFICATION_PERMISSION,
        REALTIME_NOTIFICATION_RESOURCE,
    ) not in SupersetSecurityManager.PUBLIC_ROLE_PERMISSIONS
