from typing import Literal, TypedDict

from superset.dashboards.permalink.types import DashboardPermalinkState


class ReportScheduleExtra(TypedDict):
    dashboard: DashboardPermalinkState


class ReportConfigSettings(TypedDict, total=False):
    """Settings saved in the Alerts & Reports document; absent keys use fallbacks."""

    alerts_attach_reports: bool | None
    date_format_in_email_subject: bool | None
    alert_minimum_interval: int | None
    report_minimum_interval: int | None
    limit_recipients_to_users: bool | None
    allowed_email_domains: list[str] | None


class ReportConfigDocument(TypedDict):
    """Versioned Alerts & Reports configuration stored in the key-value table."""

    version: Literal[1]
    settings: ReportConfigSettings
