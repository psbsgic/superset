"""Views used by the SqlAlchemy connector"""

from flask_appbuilder import expose
from flask_appbuilder.security.decorators import (
    has_access,
    permission_name,
)

from superset.constants import MODEL_VIEW_RW_METHOD_PERMISSION_MAP
from superset.superset_typing import FlaskResponse
from superset.views.base import BaseSupersetView


class RowLevelSecurityView(BaseSupersetView):
    route_base = "/rowlevelsecurity"
    # Use the canonical, spaced form used by the REST API and the security
    # manager allow-list (see SupersetSecurityManager.ADMIN_ONLY_VIEW_MENUS).
    # Prior to this, the view's class-derived name "RowLevelSecurity"
    # produced a second, duplicate permission alongside "Row Level Security"
    # in the admin UI — operators had to grant both for a role to work.
    class_permission_name = "Row Level Security"

    @expose("/list/")
    @has_access
    @permission_name("read")
    def list(self) -> FlaskResponse:
        return super().render_app_template()


class TableModelView(BaseSupersetView):
    class_permission_name = "Dataset"
    method_permission_name = MODEL_VIEW_RW_METHOD_PERMISSION_MAP

    @expose("/list/")
    @has_access
    def list(self) -> FlaskResponse:
        return super().render_app_template()
