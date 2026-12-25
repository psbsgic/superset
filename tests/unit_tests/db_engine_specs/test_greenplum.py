from superset.db_engine_specs.greenplum import GreenplumEngineSpec
from superset.db_engine_specs.postgres import PostgresEngineSpec


def test_greenplum_properties() -> None:
    assert GreenplumEngineSpec.engine == "greenplum"
    assert GreenplumEngineSpec.engine_name == "Greenplum"
    assert GreenplumEngineSpec.default_driver == "psycopg2"
    assert issubclass(GreenplumEngineSpec, PostgresEngineSpec)
    assert GreenplumEngineSpec._extended_aggregations == {}


def test_greenplum_metadata() -> None:
    metadata = GreenplumEngineSpec.metadata
    assert "VMware Greenplum" in metadata["description"]
    assert metadata["logo"] == "greenplum.png"
    assert "sqlalchemy-greenplum" in metadata["pypi_packages"]
    assert metadata["default_port"] == 5432
