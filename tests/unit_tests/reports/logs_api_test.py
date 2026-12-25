from superset.reports.filters import ReportExecutionLogFilter
from superset.reports.logs.api import ReportExecutionLogRestApi


def test_execution_log_api_has_ownership_base_filter() -> None:
    """
    Regression test: the schedule id in the ``/log/`` and ``/log/<id>``
    routes is caller-controlled (folded into the rison filters), so an
    editor-scoped base filter must be applied to both the list and item
    routes -- otherwise any role with generic ReportSchedule read can iterate
    every schedule's logs.
    """
    assert ReportExecutionLogRestApi.base_filters, (
        "ReportExecutionLogRestApi must apply an ownership base filter; "
        "without one, logs are readable across schedules regardless of "
        "ownership"
    )
    assert any(
        filter_class is ReportExecutionLogFilter
        for _, filter_class, _ in ReportExecutionLogRestApi.base_filters
    )
