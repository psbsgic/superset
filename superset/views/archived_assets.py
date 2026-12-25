
import logging

from flask import abort, g
from flask_appbuilder import expose

from superset import is_feature_enabled, security_manager
from superset.superset_typing import FlaskResponse
from superset.views.base import BaseSupersetView
from superset.views.utils import redirect_to_login

logger = logging.getLogger(__name__)

#: The FAB resources whose read permission admits a viewer to the shell.
#: Must stay in step with ARCHIVED_TYPES on the client, which offers each
#: viewer only the types they can read.
_ADMITTING_RESOURCES = ("Chart", "Dashboard", "Dataset")


def can_access_recently_archived() -> bool:
    """Whether the current viewer can open the archived-assets page."""
    return bool(
        is_feature_enabled("SOFT_DELETE")
        and getattr(g, "user", None)
        and not g.user.is_anonymous
        and any(
            security_manager.can_access("can_read", resource)
            for resource in _ADMITTING_RESOURCES
        )
    )


class ArchivedAssetsView(BaseSupersetView):
    """Serves the SPA shell for the Archive (Recently-Archived) view.

    The page itself is a thin shell; the per-type archive data is fetched
    through the chart/dashboard/dataset list APIs, which enforce their own
    access control, and restore and purge are gated per object by the
    per-type endpoints.

    Admission mirrors what the shell fronts: any viewer holding ``can_read``
    on **any** of the three archived types may open the page (the client then
    offers only the types they can read). ``@has_access`` cannot express
    "any of three resources" -- it binds one ``class_permission_name`` -- so
    the gate is explicit: unauthenticated requests get the same redirect to
    login that ``@has_access`` would issue, and an authenticated viewer with
    none of the three read permissions gets 403.
    """

    route_base = "/archived"

    @expose("/")
    def list(self) -> FlaskResponse:
        if not is_feature_enabled("SOFT_DELETE"):
            abort(404)
        if not g.user or g.user.is_anonymous:
            return redirect_to_login()
        if not can_access_recently_archived():
            abort(403)
        return super().render_app_template()
