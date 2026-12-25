import pytest

from superset.constants import TimeGrain
from superset.db_engine_specs.netezza import NetezzaEngineSpec
from superset.db_engine_specs.postgres import PostgresBaseEngineSpec


def test_netezza_properties() -> None:
    assert NetezzaEngineSpec.engine == "netezza"
    assert NetezzaEngineSpec.engine_name == "IBM Netezza Performance Server"
    assert NetezzaEngineSpec.default_driver == "nzpy"
    assert issubclass(NetezzaEngineSpec, PostgresBaseEngineSpec)
    assert NetezzaEngineSpec._extended_aggregations == {}


def test_netezza_metadata() -> None:
    metadata = NetezzaEngineSpec.metadata
    assert "IBM Netezza Performance Server" in metadata["description"]
    assert metadata["logo"] == "netezza.png"
    assert "nzalchemy" in metadata["pypi_packages"]
    assert metadata["default_port"] == 5480


def test_netezza_epoch_to_dttm() -> None:
    assert (
        NetezzaEngineSpec.epoch_to_dttm().format(col="ts")
        == "(timestamp 'epoch' + ts * interval '1 second')"
    )


@pytest.mark.parametrize(
    "time_grain,expected",
    [
        (None, "ts"),
        (TimeGrain.SECOND, "DATE_TRUNC('second', ts)"),
        (TimeGrain.MINUTE, "DATE_TRUNC('minute', ts)"),
        (TimeGrain.HOUR, "DATE_TRUNC('hour', ts)"),
        (TimeGrain.DAY, "DATE_TRUNC('day', ts)"),
        (TimeGrain.WEEK, "DATE_TRUNC('week', ts)"),
        (TimeGrain.MONTH, "DATE_TRUNC('month', ts)"),
        (TimeGrain.QUARTER, "DATE_TRUNC('quarter', ts)"),
        (TimeGrain.YEAR, "DATE_TRUNC('year', ts)"),
    ],
)
def test_time_grain_expressions(time_grain: str | None, expected: str) -> None:
    assert (
        NetezzaEngineSpec._time_grain_expressions[time_grain].format(col="ts")
        == expected
    )
