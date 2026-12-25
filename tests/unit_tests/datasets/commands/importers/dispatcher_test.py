"""
The HTTP-reachable dataset import dispatcher must never fall through to
the legacy v0 importer, which matches datasets purely by
(table_name, schema, database) and overrides them without any ownership
check. Legacy YAML files remain importable via the dedicated
`legacy_import_datasources` CLI command, which uses the v0 command
directly.
"""


def test_dataset_import_dispatcher_excludes_v0() -> None:
    """POST /api/v1/dataset/import/ must not dispatch to the v0 importer."""
    from superset.commands.dataset.importers import v0
    from superset.commands.dataset.importers.dispatcher import command_versions

    assert v0.ImportDatasetsCommand not in command_versions
