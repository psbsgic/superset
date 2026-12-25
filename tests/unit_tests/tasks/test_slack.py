
import pytest
from pytest_mock import MockerFixture

from superset.app import SupersetApp
from superset.constants import CACHE_DISABLED_TIMEOUT
from superset.tasks.slack import cache_channels


def test_cache_channels_requires_a_successful_cache_write(
    app: SupersetApp,
    mocker: MockerFixture,
) -> None:
    app.config["SLACK_CACHE_TIMEOUT"] = 123
    app.config["SLACK_API_RATE_LIMIT_RETRY_COUNT"] = 4
    get_channels = mocker.patch("superset.tasks.slack.get_channels")

    cache_channels.run()

    get_channels.assert_called_once_with(
        force=True,
        cache_timeout=123,
        raise_on_cache_write_error=True,
    )


def test_cache_channels_warns_when_caching_is_disabled(
    app: SupersetApp,
    mocker: MockerFixture,
) -> None:
    app.config["SLACK_CACHE_TIMEOUT"] = CACHE_DISABLED_TIMEOUT
    get_channels = mocker.patch("superset.tasks.slack.get_channels")
    logger = mocker.patch("superset.tasks.slack.logger")

    cache_channels.run()

    get_channels.assert_not_called()
    logger.warning.assert_called_once_with(
        "Skipping Slack channels cache warm-up because "
        "SLACK_CACHE_TIMEOUT disables caching"
    )


def test_cache_channels_rolls_back_a_failed_cache_write(
    app: SupersetApp,
    mocker: MockerFixture,
) -> None:
    app.config["SLACK_CACHE_TIMEOUT"] = 123
    mocker.patch(
        "superset.tasks.slack.get_channels",
        side_effect=ConnectionError("metastore unavailable"),
    )
    db = mocker.patch("superset.db")

    with pytest.raises(ConnectionError, match="metastore unavailable"):
        cache_channels.run()

    db.session.commit.assert_not_called()
    db.session.rollback.assert_called_once_with()
