from unittest.mock import patch, PropertyMock

import pytest
from sqlalchemy.exc import SQLAlchemyError

from superset.commands.dashboard.permalink.get import GetDashboardPermalinkCommand
from superset.dashboards.permalink.exceptions import (
    DashboardPermalinkGetFailedError,
    DashboardPermalinkInvalidKeyError,
)

MODULE = "superset.commands.dashboard.permalink.get"


@pytest.fixture(autouse=True)
def salt():
    with patch(
        f"{MODULE}.GetDashboardPermalinkCommand.salt",
        new_callable=PropertyMock,
        return_value="test-salt",
    ):
        yield


def test_invalid_key_raises_invalid_key_error() -> None:
    with pytest.raises(DashboardPermalinkInvalidKeyError) as excinfo:
        GetDashboardPermalinkCommand("undefined").run()
    assert excinfo.value.status == 404


def test_storage_failure_still_raises_generic_error() -> None:
    with (
        patch(f"{MODULE}.decode_permalink_id", return_value=1),
        patch(f"{MODULE}.KeyValueDAO.get_value", side_effect=SQLAlchemyError()),
        pytest.raises(DashboardPermalinkGetFailedError) as excinfo,
    ):
        GetDashboardPermalinkCommand("abc").run()
    assert not isinstance(excinfo.value, DashboardPermalinkInvalidKeyError)
    assert excinfo.value.status == 500
