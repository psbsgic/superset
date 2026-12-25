"""
The HTTP-reachable dashboard import dispatcher must never fall through to
the legacy v0 importer, which instantiates models from attacker-controlled
JSON pre-validation and overrides remote_id-matched charts/dashboards
without any ownership check. Legacy JSON files remain importable via the
dedicated `legacy_import_dashboards` CLI command, which uses the v0
command directly.
"""


def test_dashboard_import_dispatcher_excludes_v0() -> None:
    """POST /api/v1/dashboard/import/ must not dispatch to the v0 importer."""
    from superset.commands.dashboard.importers import v0
    from superset.commands.dashboard.importers.dispatcher import command_versions

    assert v0.ImportDashboardsCommand not in command_versions
