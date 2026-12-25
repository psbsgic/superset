"""Chart/dashboard ids written to the log context are coerced to ints."""

from __future__ import annotations

from typing import Any

import pytest


@pytest.mark.parametrize(
    "value,expected",
    [
        (5, 5),
        ("5", 5),
        (None, None),
        ("", None),
        ("not-an-int", None),
        ("5\nextra", None),
        ({"nested": "dict"}, None),
        (float("inf"), None),
        (float("nan"), None),
    ],
)
def test_as_int_coerces_or_drops(value: Any, expected: int | None) -> None:
    from superset.charts.data.api import ChartDataRestApi

    assert ChartDataRestApi._as_int(value) == expected


def test_map_form_data_keeps_ids_as_ints(app_context: None) -> None:
    from superset.charts.data.api import ChartDataRestApi

    api = ChartDataRestApi()
    mapped = api._map_form_data_datasource_to_dataset_id(
        {
            "form_data": {"dashboardId": "7", "slice_id": "9\nextra"},
            "datasource": {"id": 3, "type": "table"},
        }
    )
    assert mapped["dashboard_id"] == 7
    assert mapped["slice_id"] is None  # non-int string is dropped, not carried through
    assert mapped["dataset_id"] == 3
