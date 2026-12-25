
from superset.commands.dashboard.exceptions import (
    DashboardAccessDeniedError,
    DashboardNotFoundError,
)
from superset.commands.temporary_cache.exceptions import (
    TemporaryCacheAccessDeniedError,
    TemporaryCacheResourceNotFoundError,
)
from superset.daos.dashboard import DashboardDAO
from superset.models.dashboard import Dashboard


def check_access(resource_id: int) -> Dashboard:
    try:
        return DashboardDAO.get_by_id_or_slug(str(resource_id))
    except DashboardNotFoundError as ex:
        raise TemporaryCacheResourceNotFoundError from ex
    except DashboardAccessDeniedError as ex:
        raise TemporaryCacheAccessDeniedError from ex
