from click.testing import CliRunner
from pytest_mock import MockerFixture

from superset.cli.update import update_api_docs


def test_update_api_docs_fails_when_no_api_is_documented(
    mocker: MockerFixture, app_context: None
) -> None:
    """A registration regression must not report success.

    Exiting zero here leaves the committed spec in place, so a caller diffing
    the result reads staleness as "up to date".
    """
    mocker.patch("superset.cli.update.current_app.appbuilder.baseviews", [])
    write = mocker.patch("superset.cli.update.open")

    result = CliRunner().invoke(update_api_docs, [])

    assert result.exit_code != 0
    assert "No v1 API found to document" in result.output
    write.assert_not_called()
