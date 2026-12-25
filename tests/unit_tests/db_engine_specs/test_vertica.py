from superset.db_engine_specs.postgres import PostgresBaseEngineSpec
from superset.db_engine_specs.vertica import VerticaEngineSpec


def test_vertica_properties() -> None:
    assert VerticaEngineSpec.engine == "vertica"
    assert VerticaEngineSpec.engine_name == "Vertica"
    assert issubclass(VerticaEngineSpec, PostgresBaseEngineSpec)
    assert VerticaEngineSpec._extended_aggregations == {}


def test_vertica_metadata() -> None:
    metadata = VerticaEngineSpec.metadata
    assert "Vertica is a column-oriented analytics database" in metadata["description"]
    assert metadata["logo"] == "vertica.png"
    assert "sqlalchemy-vertica-python" in metadata["pypi_packages"]
    assert metadata["default_port"] == 5433
