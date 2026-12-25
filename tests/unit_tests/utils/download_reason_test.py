from unittest.mock import patch

import pytest
from flask import Flask

from superset.utils.download_reason import (
    check_download_reason,
    DOWNLOAD_REASON_MAX_LENGTH,
    DownloadReasonRequiredError,
    get_download_reason,
)
from superset.utils.log import collect_request_payload

CONFIG_KEY = "REQUIRE_DOWNLOAD_REASON"


def test_reason_from_query_string_is_trimmed(app: Flask) -> None:
    with app.test_request_context(
        "/api/v1/sqllab/export/abc/?download_reason=%20WP-1%20"
    ):
        assert get_download_reason() == "WP-1"


def test_reason_from_form_body(app: Flask) -> None:
    with app.test_request_context(
        "/api/v1/chart/data", method="POST", data={"download_reason": "audit"}
    ):
        assert get_download_reason() == "audit"


def test_reason_is_capped(app: Flask) -> None:
    long = "x" * (DOWNLOAD_REASON_MAX_LENGTH + 50)
    with app.test_request_context(f"/api/v1/chart/data?download_reason={long}"):
        assert get_download_reason() == "x" * DOWNLOAD_REASON_MAX_LENGTH


def test_blank_query_value_falls_back_to_form_body(app: Flask) -> None:
    with app.test_request_context(
        "/api/v1/chart/data?download_reason=%20%20",
        method="POST",
        data={"download_reason": "from form"},
    ):
        assert get_download_reason() == "from form"


def test_setting_off_missing_reason_passes(app: Flask) -> None:
    with (
        app.test_request_context("/api/v1/chart/data"),
        patch.dict(app.config, {CONFIG_KEY: False}),
    ):
        assert check_download_reason() is None


def test_setting_on_missing_reason_raises_400(app: Flask) -> None:
    with (
        app.test_request_context("/api/v1/chart/data"),
        patch.dict(app.config, {CONFIG_KEY: True}),
    ):
        with pytest.raises(DownloadReasonRequiredError) as excinfo:
            check_download_reason()
    assert excinfo.value.status == 400


def test_setting_on_blank_reason_raises(app: Flask) -> None:
    with (
        app.test_request_context("/api/v1/chart/data?download_reason=%20%20"),
        patch.dict(app.config, {CONFIG_KEY: True}),
    ):
        with pytest.raises(DownloadReasonRequiredError):
            check_download_reason()


def test_reason_is_part_of_the_event_log_payload(app: Flask) -> None:
    """No extra wiring: the event logger merges request params into logs.json."""
    with app.test_request_context("/api/v1/chart/data?download_reason=WP-1"):
        assert check_download_reason() == "WP-1"
        assert collect_request_payload()["download_reason"] == "WP-1"
