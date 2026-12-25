from datetime import datetime

import pytest

from superset.db_engine_specs.datafusion import DataFusionEngineSpec
from tests.unit_tests.db_engine_specs.utils import assert_convert_dttm
from tests.unit_tests.fixtures.common import dttm  # noqa: F401


@pytest.mark.parametrize(
    "target_type,expected_result",
    [
        ("Date", "DATE '2019-01-02'"),
        ("DATE", "DATE '2019-01-02'"),
        ("DateTime", "TIMESTAMP '2019-01-02 03:04:05.678900'"),
        ("TimeStamp", "TIMESTAMP '2019-01-02 03:04:05.678900'"),
        ("TIMESTAMP", "TIMESTAMP '2019-01-02 03:04:05.678900'"),
        ("UnknownType", None),
    ],
)
def test_convert_dttm(
    target_type: str,
    expected_result: str | None,
    dttm: datetime,  # noqa: F811
) -> None:
    assert_convert_dttm(DataFusionEngineSpec, target_type, expected_result, dttm)


def test_epoch_to_dttm() -> None:
    assert DataFusionEngineSpec.epoch_to_dttm().format(col="ts") == "from_unixtime(ts)"


@pytest.mark.parametrize(
    "time_grain,expected",
    [
        (None, "ts"),
        ("PT1S", "DATE_TRUNC('second', ts)"),
        (
            "PT5S",
            "DATE_BIN(INTERVAL '5 seconds', ts, TIMESTAMP '1970-01-01 00:00:00')",
        ),
        (
            "PT30S",
            "DATE_BIN(INTERVAL '30 seconds', ts, TIMESTAMP '1970-01-01 00:00:00')",
        ),
        ("PT1M", "DATE_TRUNC('minute', ts)"),
        (
            "PT5M",
            "DATE_BIN(INTERVAL '5 minutes', ts, TIMESTAMP '1970-01-01 00:00:00')",
        ),
        (
            "PT10M",
            "DATE_BIN(INTERVAL '10 minutes', ts, TIMESTAMP '1970-01-01 00:00:00')",
        ),
        (
            "PT15M",
            "DATE_BIN(INTERVAL '15 minutes', ts, TIMESTAMP '1970-01-01 00:00:00')",
        ),
        (
            "PT30M",
            "DATE_BIN(INTERVAL '30 minutes', ts, TIMESTAMP '1970-01-01 00:00:00')",
        ),
        ("PT1H", "DATE_TRUNC('hour', ts)"),
        ("P1D", "DATE_TRUNC('day', ts)"),
        ("P1W", "DATE_TRUNC('week', ts)"),
        ("P1M", "DATE_TRUNC('month', ts)"),
        ("P3M", "DATE_TRUNC('quarter', ts)"),
        ("P1Y", "DATE_TRUNC('year', ts)"),
    ],
)
def test_time_grain_expressions(time_grain: str | None, expected: str) -> None:
    assert (
        DataFusionEngineSpec._time_grain_expressions[time_grain].format(col="ts")
        == expected
    )
