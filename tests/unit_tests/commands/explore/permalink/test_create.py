from unittest.mock import patch

import pytest
from jinja2.exceptions import TemplateError, TemplateSyntaxError

from superset.commands.explore.permalink.create import CreateExplorePermalinkCommand
from superset.exceptions import SupersetTemplateException

check_chart_access = "superset.commands.explore.permalink.create.check_chart_access"


def test_create_permalink_malformed_jinja_template() -> None:
    # ``check_chart_access`` funnels into ``raise_for_access`` which re-parses the
    # query's unrendered Jinja via ``process_jinja_sql`` and can raise a raw
    # ``TemplateError`` (e.g. an unclosed ``{% if %}``). ``TemplateSyntaxError`` is
    # a subclass of ``TemplateError``. It must surface as a
    # ``SupersetTemplateException`` (422), not propagate as an opaque 500.
    assert issubclass(TemplateSyntaxError, TemplateError)

    command = CreateExplorePermalinkCommand(
        {"formData": {"datasource": "1__table", "slice_id": 1}}
    )

    with patch(
        check_chart_access,
        side_effect=TemplateSyntaxError("unexpected end of template", lineno=1),
    ):
        with pytest.raises(SupersetTemplateException):
            command.run()
