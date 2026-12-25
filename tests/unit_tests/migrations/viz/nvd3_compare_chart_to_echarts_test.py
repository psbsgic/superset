from typing import Any

from superset.migrations.shared.migrate_viz import MigrateCompareChart
from tests.unit_tests.migrations.viz.utils import (
    migrate_and_assert,
    TIMESERIES_SOURCE_FORM_DATA,
    TIMESERIES_TARGET_FORM_DATA,
)

SOURCE_FORM_DATA: dict[str, Any] = {
    "viz_type": "compare",
}

TARGET_FORM_DATA: dict[str, Any] = {
    "form_data_bak": SOURCE_FORM_DATA,
    "viz_type": "echarts_timeseries_line",
    # the percent-change view the nvd3 renderer computed client-side
    "rebase_percent_change": True,
}


def test_migration() -> None:
    SOURCE_FORM_DATA.update(TIMESERIES_SOURCE_FORM_DATA)
    TARGET_FORM_DATA.update(TIMESERIES_TARGET_FORM_DATA)
    migrate_and_assert(MigrateCompareChart, SOURCE_FORM_DATA, TARGET_FORM_DATA)
