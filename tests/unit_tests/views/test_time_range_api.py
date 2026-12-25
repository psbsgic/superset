"""``/api/v1/time_range/`` must honor the relative start/end config."""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

import pytest
import rison

from superset.app import SupersetApp


def _until(client: Any, time_range: str) -> datetime:
    response = client.get(f"/api/v1/time_range/?q={rison.dumps(time_range)}")
    assert response.status_code == 200
    return datetime.fromisoformat(response.json["result"][0]["until"])


@pytest.mark.usefixtures("full_api_access")
def test_time_range_defaults_to_today(app: SupersetApp, client: Any) -> None:
    app.config["DEFAULT_RELATIVE_END_TIME"] = "today"
    today = datetime.combine(datetime.now().date(), datetime.min.time())

    assert _until(client, "Last month") == today


@pytest.mark.usefixtures("full_api_access")
def test_time_range_honors_relative_end_config(app: SupersetApp, client: Any) -> None:
    app.config["DEFAULT_RELATIVE_END_TIME"] = "tomorrow"
    tomorrow = datetime.combine(datetime.now().date(), datetime.min.time()) + timedelta(
        days=1
    )

    assert _until(client, "Last month") == tomorrow
