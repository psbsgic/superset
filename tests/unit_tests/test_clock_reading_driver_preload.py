"""Pin the harness guarantee behind ``_preload_clock_reading_drivers``.

``clickhouse_connect`` reads the local timezone at import time and fails
under a ``freeze_time`` clock, so the unit-test session imports it before any
test runs. A test can therefore resolve the ClickHouse engine spec under a
frozen clock on any worker, regardless of what ran before it. This test
asserts that guarantee directly; if the preload fixture is removed, it fails
on any worker where nothing else happened to import the driver first.
"""

import importlib.util
import sys

import pytest
from freezegun import freeze_time


@pytest.mark.skipif(
    importlib.util.find_spec("clickhouse_connect") is None,
    reason="clickhouse_connect is not installed",
)
def test_clock_reading_driver_is_preloaded_before_tests() -> None:
    """Verify the session fixture imports the driver before tests run."""
    assert "clickhouse_connect" in sys.modules


@pytest.mark.skipif(
    importlib.util.find_spec("clickhouse_connect") is None,
    reason="clickhouse_connect is not installed",
)
@freeze_time("2021-04-01T00:00:00Z")
def test_clickhouse_engine_spec_resolves_under_frozen_clock() -> None:
    """Verify the ClickHouse Connect engine spec resolves under a frozen clock."""
    # Defer the engine-spec package import until after the session preload;
    # a module-top import would execute during collection, before the fixture.
    from superset.db_engine_specs import get_engine_spec

    assert (
        get_engine_spec("clickhousedb", "connect").__name__
        == "ClickHouseConnectEngineSpec"
    )
