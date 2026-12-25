from flask_appbuilder import permission_name
from flask_appbuilder.api import expose
from flask_appbuilder.security.decorators import has_access

from superset.superset_typing import FlaskResponse

from .base import BaseSupersetView


class AnnotationLayerView(BaseSupersetView):
    route_base = "/annotationlayer"
    class_permission_name = "Annotation"

    @expose("/list/")
    @has_access
    @permission_name("read")
    def list(self) -> FlaskResponse:
        return super().render_app_template()

    @expose("/<int:pk>/annotation")
    @has_access
    @permission_name("read")
    def get(self, pk: int) -> FlaskResponse:  # pylint: disable=unused-argument
        return super().render_app_template()
