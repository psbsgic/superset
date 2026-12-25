
"""Shared fixtures for dashboard tool tests."""

from collections.abc import Iterator
from unittest.mock import Mock, patch

import pytest

from superset.mcp_service.app import mcp


@pytest.fixture
def mcp_server() -> object:
    return mcp


@pytest.fixture(autouse=True)
def mock_auth() -> Iterator[Mock]:
    """Mock authentication for all tests in this directory."""
    with patch("superset.mcp_service.auth.get_user_from_request") as mock_get_user:
        with patch("superset.security_manager.raise_for_editorship"):
            mock_user: Mock = Mock()
            mock_user.id = 1
            mock_user.username = "admin"
            mock_get_user.return_value = mock_user
            yield mock_get_user
