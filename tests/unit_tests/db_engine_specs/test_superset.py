from superset.db_engine_specs.shillelagh import ShillelaghEngineSpec
from superset.db_engine_specs.superset import SupersetEngineSpec


def test_superset_properties() -> None:
    assert SupersetEngineSpec.engine == "superset"
    assert SupersetEngineSpec.engine_name == "Superset meta database"
    assert SupersetEngineSpec.default_driver == ""
    assert issubclass(SupersetEngineSpec, ShillelaghEngineSpec)
    assert SupersetEngineSpec.supports_file_upload is False


def test_superset_metadata() -> None:
    metadata = SupersetEngineSpec.metadata
    assert "Superset meta database" in metadata["description"]
    assert metadata["logo"] == "superset.svg"
    assert metadata["connection_string"] == "superset://"
