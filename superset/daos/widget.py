from superset.daos.base import BaseDAO
from superset.widgets.filters import WidgetFilter
from superset.widgets.models import Widget


class WidgetDAO(BaseDAO[Widget]):
    base_filter = WidgetFilter
