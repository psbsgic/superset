def test_sqllab_bootstrap_database_schema_includes_engine_information() -> None:
    """
    The OpenAPI contract for `GET /api/v1/sqllab/` documents `engine_information`
    (including `identifier_quote`) on each database entry, matching what
    `bootstrap_sqllab_data` actually returns.
    """
    from superset.sqllab.schemas import SQLLabBootstrapDatabaseSchema

    schema = SQLLabBootstrapDatabaseSchema()
    result = schema.dump(
        {
            "id": 1,
            "database_name": "my_database",
            "backend": "mysql",
            "allow_file_upload": False,
            "allow_ctas": False,
            "allow_cvas": False,
            "allow_dml": False,
            "allow_run_async": False,
            "allow_multi_catalog": False,
            "allows_cost_estimate": None,
            "allows_subquery": True,
            "allows_virtual_table_explore": True,
            "disable_data_preview": False,
            "disable_drill_to_detail": False,
            "expose_in_sqllab": True,
            "force_ctas_schema": None,
            "engine_information": {
                "supports_offset": True,
                "identifier_quote": {"start": "`", "end": "`"},
            },
        }
    )

    assert result["engine_information"] == {
        "supports_offset": True,
        "identifier_quote": {"start": "`", "end": "`"},
    }
