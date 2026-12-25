
from importlib import util
from pathlib import Path
from unittest.mock import patch

from fastmcp import FastMCP
from fastmcp.server import create_proxy


def test_simple_proxy_builds_and_runs() -> None:
    """Build the real proxy without starting a transport or changing signal handlers."""
    path = Path(__file__).resolve().parents[2] / "superset/mcp_service/simple_proxy.py"
    spec = util.spec_from_file_location("simple_proxy", path)
    assert spec is not None
    assert spec.loader is not None
    module = util.module_from_spec(spec)
    spec.loader.exec_module(module)

    with (
        patch("fastmcp.server.create_proxy", wraps=create_proxy) as mock_create,
        patch.object(FastMCP, "run") as mock_run,
        patch.object(module.signal, "signal"),
    ):
        module.main()

    mock_create.assert_called_once_with("http://localhost:5008/mcp/", name="MCP Proxy")
    assert isinstance(module.proxy, FastMCP)
    assert module.proxy.name == "MCP Proxy"
    mock_run.assert_called_once_with()
