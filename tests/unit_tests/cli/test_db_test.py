
from unittest.mock import patch

from rich.console import Console

from superset.cli.test_db import collect_connection_info


def test_collect_connection_info_masking() -> None:
    """Test that passwords are masked in CLI output."""
    console = Console()
    uri = "postgresql://user:pass@host/db"

    with patch("builtins.input", return_value="n"):
        # We need to mock sys.stdin.read because collect_connection_info might read it
        with patch("sys.stdin.read", return_value="{}"):
            with console.capture() as capture:
                collect_connection_info(console, uri)

            output = capture.get()
            assert "user:pass@" not in output
            assert "***" in output
            assert "host" in output
