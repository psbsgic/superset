"""
Shared import guard for the per-dialect testcontainers modules
(tests/testcontainers/db_engine_specs/test_*.py), each of which needs its
own optional `testcontainers[...]` driver submodule to even import.
"""

import importlib
import os


def require_driver(module_name: str) -> None:
    """
    Import `module_name`, a dialect's `testcontainers` driver submodule.

    Most environments treat that driver as optional: a bare local `pytest`
    run, or another CI job that never installed the `testcontainers` extras,
    should skip the module rather than fail collection outright.

    The dedicated per-dialect CI job (.github/workflows/testcontainers.yml)
    sets SUPERSET_TESTCONTAINERS_STRICT, because there the driver is not
    optional -- that job's matrix installs exactly this one driver for
    exactly this one module. A broken or missing import there means the job
    is misconfigured, and should fail loudly instead of silently reporting
    a misleadingly green, zero-tests-run result.
    """
    if os.environ.get("SUPERSET_TESTCONTAINERS_STRICT"):
        importlib.import_module(module_name)
    else:
        import pytest

        pytest.importorskip(module_name)
