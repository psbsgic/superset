import logging
from functools import partial

from superset.commands.base import BaseCommand
from superset.commands.dashboard.exceptions import (
    DashboardFaveError,
)
from superset.daos.dashboard import DashboardDAO
from superset.models.dashboard import Dashboard
from superset.utils.decorators import on_error, transaction

logger = logging.getLogger(__name__)


class AddFavoriteDashboardCommand(BaseCommand):
    def __init__(self, dashboard_id: int) -> None:
        self._dashboard_id = dashboard_id
        self._dashboard: Dashboard | None = None

    @transaction(on_error=partial(on_error, reraise=DashboardFaveError))
    def run(self) -> None:
        self.validate()
        if self._dashboard:
            return DashboardDAO.add_favorite(self._dashboard)

    def validate(self) -> None:
        # Raises DashboardNotFoundError or DashboardAccessDeniedError
        dashboard = DashboardDAO.get_by_id_or_slug(self._dashboard_id)
        self._dashboard = dashboard
