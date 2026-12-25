from flask import abort, redirect, url_for
from flask_appbuilder import expose, has_access
from flask_appbuilder.security.decorators import permission_name

from superset.extensions import feature_flag_manager
from superset.superset_typing import FlaskResponse
from superset.views.base import BaseSupersetView


class CanvasView(BaseSupersetView):
    """Serves the SPA for the canvas list and canvas pages."""

    route_base = "/canvas"
    class_permission_name = "Canvas"
    default_view = "list"

    @expose("/")
    @has_access
    @permission_name("read")
    def root(self) -> FlaskResponse:
        if not feature_flag_manager.is_feature_enabled("CANVAS"):
            return abort(404)
        return redirect(url_for("CanvasView.list"))

    @expose("/list/")
    @has_access
    @permission_name("read")
    def list(self) -> FlaskResponse:
        if not feature_flag_manager.is_feature_enabled("CANVAS"):
            return abort(404)
        return super().render_app_template()

    @expose("/<id_or_slug>/")
    @has_access
    @permission_name("read")
    def show(self, id_or_slug: str) -> FlaskResponse:  # pylint: disable=unused-argument
        if not feature_flag_manager.is_feature_enabled("CANVAS"):
            return abort(404)
        return super().render_app_template()
