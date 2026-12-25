from superset.db_engine_specs.postgres import PostgresBaseEngineSpec
from superset.db_engine_specs.yugabytedb import YugabyteDBEngineSpec


def test_yugabytedb_properties() -> None:
    assert YugabyteDBEngineSpec.engine == "yugabytedb"
    assert YugabyteDBEngineSpec.engine_name == "YugabyteDB"
    assert YugabyteDBEngineSpec.default_driver == "psycopg2"
    assert issubclass(YugabyteDBEngineSpec, PostgresBaseEngineSpec)
    assert YugabyteDBEngineSpec._extended_aggregations == {}


def test_yugabytedb_metadata() -> None:
    metadata = YugabyteDBEngineSpec.metadata
    assert "YugabyteDB is a distributed SQL database" in metadata["description"]
    assert metadata["logo"] == "yugabyte.png"
    assert "psycopg2" in metadata["pypi_packages"]
    assert metadata["default_port"] == 5433
