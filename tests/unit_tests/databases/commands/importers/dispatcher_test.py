from unittest.mock import MagicMock

import pytest
from pytest_mock import MockerFixture

from superset.commands.exceptions import ImportFailedError, ImportRefusedError


def test_a_refused_bundle_is_not_logged_as_an_error(mocker: MockerFixture) -> None:
    """
    A bundle refused for what it contains is the client's to fix, so it is not
    logged with a traceback; the error handler reports it as a warning.
    """
    from superset.commands.database.importers import dispatcher

    command: MagicMock = mocker.MagicMock()
    command.return_value.run.side_effect = ImportRefusedError("refused")
    mocker.patch.object(dispatcher, "command_versions", [command])
    logger: MagicMock = mocker.patch.object(dispatcher, "logger")

    with pytest.raises(ImportRefusedError):
        dispatcher.ImportDatabasesCommand({}).run()

    logger.exception.assert_not_called()


def test_an_unexpected_import_failure_is_still_logged(mocker: MockerFixture) -> None:
    from superset.commands.database.importers import dispatcher

    command: MagicMock = mocker.MagicMock()
    command.return_value.run.side_effect = ImportFailedError("broken")
    mocker.patch.object(dispatcher, "command_versions", [command])
    logger: MagicMock = mocker.patch.object(dispatcher, "logger")

    with pytest.raises(ImportFailedError):
        dispatcher.ImportDatabasesCommand({}).run()

    logger.exception.assert_called_once()
