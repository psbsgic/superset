
"""Tests for the stdio proxy entry point used by ``run_proxy.sh``."""

from unittest.mock import patch

from fastmcp import FastMCP
from fastmcp.server import create_proxy

from superset.mcp_service import simple_proxy


def test_main_builds_real_proxy_and_runs_it() -> None:
    """``main()`` creates a real FastMCP proxy with the supported API.

    ``create_proxy`` is exercised unmocked (only wrapped) so the test fails if
    the installed FastMCP no longer provides it (``FastMCP.as_proxy`` was
    removed in FastMCP 4).
    """
    with (
        patch("fastmcp.server.create_proxy", wraps=create_proxy) as spy,
        patch.object(FastMCP, "run") as mock_run,
        patch.object(simple_proxy.signal, "signal"),
        patch.object(simple_proxy, "proxy", None),
    ):
        simple_proxy.main()
        built = simple_proxy.proxy

    spy.assert_called_once_with("http://localhost:5008/mcp/", name="MCP Proxy")
    assert isinstance(built, FastMCP)
    assert built.name == "MCP Proxy"
    mock_run.assert_called_once_with()
