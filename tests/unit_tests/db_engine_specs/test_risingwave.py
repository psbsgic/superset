from superset.db_engine_specs.postgres import PostgresEngineSpec
from superset.db_engine_specs.risingwave import RisingWaveDbEngineSpec


def test_risingwave_properties() -> None:
    assert RisingWaveDbEngineSpec.engine == "risingwave"
    assert RisingWaveDbEngineSpec.engine_name == "RisingWave"
    assert issubclass(RisingWaveDbEngineSpec, PostgresEngineSpec)
    assert RisingWaveDbEngineSpec._extended_aggregations == {}


def test_risingwave_metadata() -> None:
    metadata = RisingWaveDbEngineSpec.metadata
    assert "RisingWave is a distributed streaming database" in metadata["description"]
    assert metadata["logo"] == "risingwave.svg"
    assert "sqlalchemy-risingwave" in metadata["pypi_packages"]
    assert metadata["default_port"] == 4566
    assert "risingwave://" in metadata["connection_string"]
