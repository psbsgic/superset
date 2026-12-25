from superset.db_engine_specs.solr import SolrEngineSpec


def test_solr_properties() -> None:
    assert SolrEngineSpec.engine == "solr"
    assert SolrEngineSpec.engine_name == "Apache Solr"
    assert SolrEngineSpec.allows_joins is False
    assert SolrEngineSpec.allows_subqueries is False


def test_solr_metadata() -> None:
    metadata = SolrEngineSpec.metadata
    assert "Apache Solr" in metadata["description"]
    assert metadata["logo"] == "apache-solr.png"
    assert "sqlalchemy-solr" in metadata["pypi_packages"]
    assert metadata["default_port"] == 8983
    assert "solr://" in metadata["connection_string"]


def test_time_grain_expressions() -> None:
    assert SolrEngineSpec._time_grain_expressions[None].format(col="ts") == "ts"
