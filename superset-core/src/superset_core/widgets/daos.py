
"""
Widget Data Access Object API for superset-core.

Provides widget-related DAO classes that will be replaced by host
implementations during initialization.

Usage:
    from superset_core.widgets.daos import WidgetDAO
"""

from superset_core.common.daos import BaseDAO
from superset_core.widgets.models import WidgetModel


class WidgetDAO(BaseDAO[WidgetModel]):
    """
    Abstract Widget DAO interface.

    Host implementations will replace this class during initialization
    with a concrete implementation providing actual functionality. Lookups go
    through the host's access filter, so callers only see widgets the current
    user may read.
    """

    # Class variables that will be set by host implementation
    model_cls = None
    base_filter = None
    id_column_name = "id"
    uuid_column_name = "uuid"
