from __future__ import annotations

from pytest_mock import MockerFixture


def test_a_binding_reports_each_columns_type(mocker: MockerFixture) -> None:
    from superset.canvas.data import run_binding

    mocker.patch("superset.charts.schemas.ChartDataQueryContextSchema")
    command = mocker.patch(
        "superset.commands.chart.data.get_data_command.ChartDataCommand"
    )
    command.return_value.run.return_value = {
        "queries": [
            {
                "data": [{"ds": 1706659200000, "count": 3}],
                "colnames": ["ds", "count"],
                "coltypes": [2, 0],
            }
        ]
    }

    data = run_binding({"datasetId": 1, "metrics": ["count"]})

    assert data.coltypes == {"ds": 2, "count": 0}
