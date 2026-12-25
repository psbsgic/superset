import importlib

import sqlalchemy.orm as orm


def test_add_implicit_tags_script_leaves_mappers_configurable() -> None:
    """Importing the migration script must not poison the mapper registry.

    Alembic imports every version script when it walks revision history (the
    unit-test app fixture triggers this via its pending-migration check), so a
    script whose throwaway declarative models cannot be configured breaks
    ``configure_mappers()`` process-wide for whichever test happens to trigger
    mapper configuration next.
    """
    importlib.import_module(
        "superset.migrations.versions.2018-07-26_11-10_c82ee8a39623_add_implicit_tags"
    )

    orm.configure_mappers()
