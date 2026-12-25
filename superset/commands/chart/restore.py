"""Command to restore a soft-deleted chart."""

from superset.commands.chart.exceptions import (
    ChartForbiddenError,
    ChartNotFoundError,
    ChartRestoreFailedError,
)
from superset.commands.restore import BaseRestoreCommand
from superset.daos.chart import ChartDAO
from superset.models.slice import Slice


class RestoreChartCommand(BaseRestoreCommand[Slice]):
    """Restore a soft-deleted chart by clearing its ``deleted_at`` field.

    All transactional wrapping and validation lives in
    ``BaseRestoreCommand``; this subclass is purely declarative.
    """

    dao = ChartDAO
    not_found_exc = ChartNotFoundError
    forbidden_exc = ChartForbiddenError
    restore_failed_exc = ChartRestoreFailedError
