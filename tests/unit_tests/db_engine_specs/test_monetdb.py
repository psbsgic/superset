import pytest

from superset.constants import TimeGrain
from superset.db_engine_specs.monetdb import MonetDbEngineSpec


def test_monetdb_properties() -> None:
    assert MonetDbEngineSpec.engine == "monetdb"
    assert MonetDbEngineSpec.engine_name == "MonetDB"
    assert MonetDbEngineSpec.default_driver == "pymonetdb"


def test_monetdb_metadata() -> None:
    metadata = MonetDbEngineSpec.metadata
    assert "MonetDB is an open-source column-oriented" in metadata["description"]
    assert metadata["logo"] == "monet-db.png"
    assert "sqlalchemy-monetdb" in metadata["pypi_packages"]
    assert metadata["default_port"] == 50000


@pytest.mark.parametrize(
    "time_grain,expected",
    [
        (None, "ts"),
        (TimeGrain.SECOND, "CAST(FLOOR(EXTRACT(EPOCH FROM ts)) AS TIMESTAMP)"),
        (
            TimeGrain.MINUTE,
            "CAST(ts AS TIMESTAMP) - CAST(EXTRACT(SECOND FROM ts) AS INTERVAL SECOND)",
        ),
        (
            TimeGrain.HOUR,
            "CAST(ts AS TIMESTAMP) - "
            "CAST(EXTRACT(MINUTE FROM ts) AS INTERVAL MINUTE) - "
            "CAST(EXTRACT(SECOND FROM ts) AS INTERVAL SECOND)",
        ),
        (TimeGrain.DAY, "CAST(ts AS DATE)"),
        (
            TimeGrain.MONTH,
            "CAST(EXTRACT(YEAR FROM ts) || '-' || "
            "LPAD(CAST(EXTRACT(MONTH FROM ts) AS VARCHAR), 2, '0') || '-01' AS DATE)",
        ),
        (TimeGrain.YEAR, "CAST(EXTRACT(YEAR FROM ts) || '-01-01' AS DATE)"),
    ],
)
def test_time_grain_expressions(time_grain: str | None, expected: str) -> None:
    assert (
        MonetDbEngineSpec._time_grain_expressions[time_grain].format(col="ts")
        == expected
    )
