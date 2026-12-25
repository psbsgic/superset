# flake8: noqa
# type: ignore

"""Config for the semantic-view Playwright step only.

Kept out of ``superset_test_config`` so that the extension loader and the
in-memory stub provider never run for the unit, integration or required
Playwright suites. The stub registers through the real extension mechanism
(``ENABLE_EXTENSIONS`` + ``LOCAL_EXTENSIONS``), so its layer type is
``extensions.superset-e2e.semantic-stub.stub``.
"""

from pathlib import Path
from typing import Any

from .superset_test_config import *  # noqa: F403

FEATURE_FLAGS: dict[str, Any] = {
    **FEATURE_FLAGS,  # noqa: F405
    "ENABLE_EXTENSIONS": True,
    "SEMANTIC_LAYERS": True,
}

LOCAL_EXTENSIONS: list[str] = [
    str(Path(__file__).resolve().parents[1] / "e2e_extensions" / "semantic_stub")
]
