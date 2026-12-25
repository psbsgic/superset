from superset.db_engine_specs.iotdb import IoTDBEngineSpec


def test_iotdb_properties() -> None:
    assert IoTDBEngineSpec.engine == "iotdb"
    assert IoTDBEngineSpec.engine_name == "Apache IoTDB"


def test_iotdb_metadata() -> None:
    metadata = IoTDBEngineSpec.metadata
    assert "Apache IoTDB is a time series database" in metadata["description"]
    assert metadata["logo"] == "apache-iotdb.svg"
    assert "apache-iotdb" in metadata["pypi_packages"]
    assert metadata["default_port"] == 6667
    assert "iotdb://" in metadata["connection_string"]


def test_time_grain_expressions() -> None:
    assert IoTDBEngineSpec._time_grain_expressions[None].format(col="ts") == "ts"
