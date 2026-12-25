"""The canvas and widget APIs exist with CANVAS off, but answer 404."""

from typing import Any

import pytest


@pytest.mark.parametrize("app", [{"FEATURE_FLAGS": {"CANVAS": False}}], indirect=True)
@pytest.mark.parametrize(
    "url",
    ["/api/v1/canvas/", "/api/v1/canvas/schema", "/api/v1/widgets/types"],
)
def test_apis_answer_404_while_canvas_is_off(
    client: Any, full_api_access: None, url: str
) -> None:
    assert client.get(url).status_code == 404


def test_api_permissions_exist_with_canvas_off(app: Any) -> None:
    from superset.extensions import appbuilder

    names = {view.__class__.__name__ for view in appbuilder.baseviews}
    assert {"CanvasRestApi", "WidgetControlsRestApi"} <= names
