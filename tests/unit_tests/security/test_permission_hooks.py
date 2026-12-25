"""Tests for config-based permission extension hooks.

Follows the same pattern as EXTRA_DYNAMIC_QUERY_FILTERS tests in
tests/unit_tests/databases/api_test.py.
"""

from unittest.mock import Mock


def test_raise_for_access_bypass_skips_checks(app_context: None, monkeypatch):
    """EXTRA_RAISE_FOR_ACCESS_BYPASS returning True skips all permission checks."""
    from flask import current_app

    from superset import security_manager

    bypass_mock = Mock(return_value=True)
    monkeypatch.setitem(
        current_app.config, "EXTRA_RAISE_FOR_ACCESS_BYPASS", bypass_mock
    )

    security_manager.raise_for_access(dashboard=None, chart=None)
    assert bypass_mock.call_count == 1


def test_raise_for_access_no_bypass_without_config(app_context: None, monkeypatch):
    """Without EXTRA_RAISE_FOR_ACCESS_BYPASS, normal checks proceed."""
    from flask import current_app

    from superset import security_manager

    monkeypatch.setitem(current_app.config, "EXTRA_RAISE_FOR_ACCESS_BYPASS", None)
    security_manager.raise_for_access(dashboard=None, chart=None)
