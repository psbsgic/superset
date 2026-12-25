from superset.db_engine_specs.hologres import HologresEngineSpec
from superset.db_engine_specs.postgres import PostgresBaseEngineSpec


def test_hologres_properties() -> None:
    assert HologresEngineSpec.engine == "hologres"
    assert HologresEngineSpec.engine_name == "Hologres"
    assert HologresEngineSpec.default_driver == "psycopg2"
    assert issubclass(HologresEngineSpec, PostgresBaseEngineSpec)
    assert HologresEngineSpec._extended_aggregations == {}


def test_hologres_metadata() -> None:
    metadata = HologresEngineSpec.metadata
    assert "Hologres" in metadata["description"]
    assert metadata["logo"] == "hologres.png"
    assert "psycopg2" in metadata["pypi_packages"]
    assert metadata["default_port"] == 80
