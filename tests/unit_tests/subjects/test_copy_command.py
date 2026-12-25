
from unittest.mock import MagicMock, patch

import pytest

from superset.commands.dashboard.copy import CopyDashboardCommand
from superset.commands.dashboard.exceptions import (
    DashboardForbiddenError,
    DashboardInvalidError,
)


def _make_dashboard() -> MagicMock:
    dash = MagicMock()
    dash.id = 1
    dash.dashboard_title = "Original Dashboard"
    return dash


def _make_security_manager(is_editor: bool) -> MagicMock:
    sm = MagicMock()
    sm.is_editor = MagicMock(return_value=is_editor)
    return sm


VALID_DATA = {
    "dashboard_title": "Copied Dashboard",
    "json_metadata": "{}",
}


def test_copy_dashboard_validate_non_editor_forbidden():
    """Non-editors cannot copy a dashboard (is_editor returns False)."""
    dash = _make_dashboard()
    cmd = CopyDashboardCommand(dash, VALID_DATA)
    mock_sm = _make_security_manager(is_editor=False)

    with patch(
        "superset.commands.dashboard.copy.security_manager",
        mock_sm,
    ):
        with pytest.raises(DashboardForbiddenError):
            cmd.validate()
        mock_sm.is_editor.assert_called_once_with(dash)


def test_copy_dashboard_validate_editor_allowed():
    """Editors can copy a dashboard (is_editor returns True)."""
    dash = _make_dashboard()
    cmd = CopyDashboardCommand(dash, VALID_DATA)
    mock_sm = _make_security_manager(is_editor=True)

    with patch(
        "superset.commands.dashboard.copy.security_manager",
        mock_sm,
    ):
        cmd.validate()  # should not raise
        mock_sm.is_editor.assert_called_once_with(dash)


def test_copy_dashboard_validate_missing_title():
    """Missing dashboard_title raises DashboardInvalidError."""
    dash = _make_dashboard()
    data = {"json_metadata": "{}"}
    cmd = CopyDashboardCommand(dash, data)

    with pytest.raises(DashboardInvalidError):
        cmd.validate()


def test_copy_dashboard_validate_missing_json_metadata():
    """Missing json_metadata raises DashboardInvalidError."""
    dash = _make_dashboard()
    data = {"dashboard_title": "Copied Dashboard"}
    cmd = CopyDashboardCommand(dash, data)

    with pytest.raises(DashboardInvalidError):
        cmd.validate()
