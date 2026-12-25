from __future__ import annotations

from collections.abc import Iterable
from typing import TYPE_CHECKING

from superset.commands.security.exceptions import RLSDatasourceForbiddenError
from superset.extensions import security_manager

if TYPE_CHECKING:
    from superset.connectors.sqla.models import SqlaTable


def raise_for_datasource_access(tables: Iterable[SqlaTable]) -> None:
    """Enforce datasource access for every table referenced by an RLS rule.

    A caller may only create, update, or delete an RLS rule if they can access
    every datasource it references. This mirrors the standard datasource access
    checks applied elsewhere and is shared by the RLS rule commands to keep the
    enforcement consistent.

    :raises RLSDatasourceForbiddenError: if the caller cannot access one or more
        of the referenced datasources.
    """
    for table in tables:
        if not security_manager.can_access_datasource(datasource=table):
            raise RLSDatasourceForbiddenError()
