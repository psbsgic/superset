"""Command that restores a dataset (and its columns/metrics) to a
previous version."""

from __future__ import annotations

from superset.commands.dataset.exceptions import (
    DatasetForbiddenError,
    DatasetNotFoundError,
    DatasetUpdateFailedError,
)
from superset.commands.version_restore import BaseRestoreVersionCommand
from superset.connectors.sqla.models import SqlaTable


class RestoreDatasetVersionCommand(BaseRestoreVersionCommand):
    """Revert a dataset (and its columns + metrics — the aggregate's own
    parts) to a previous version. See
    :class:`superset.commands.chart.restore_version.RestoreChartVersionCommand`
    for the general contract.
    """

    model_cls = SqlaTable
    not_found_exc = DatasetNotFoundError
    forbidden_exc = DatasetForbiddenError
    failed_exc = DatasetUpdateFailedError
