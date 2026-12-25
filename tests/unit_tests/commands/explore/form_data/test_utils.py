import pytest
from pytest_mock import MockerFixture

from superset.commands.chart.exceptions import (
    ChartAccessDeniedError,
    ChartNotFoundError,
)
from superset.commands.dataset.exceptions import (
    DatasetAccessDeniedError,
    DatasetNotFoundError,
)
from superset.commands.explore.form_data.utils import check_access
from superset.commands.temporary_cache.exceptions import (
    TemporaryCacheAccessDeniedError,
    TemporaryCacheResourceNotFoundError,
)
from superset.errors import ErrorLevel, SupersetError, SupersetErrorType
from superset.exceptions import SupersetSecurityException
from superset.utils.core import DatasourceType


@pytest.mark.parametrize(
    "error, expected",
    [
        (ChartAccessDeniedError(), TemporaryCacheAccessDeniedError),
        (DatasetAccessDeniedError(), TemporaryCacheAccessDeniedError),
        (
            SupersetSecurityException(
                SupersetError(
                    message="Query access denied",
                    error_type=SupersetErrorType.QUERY_SECURITY_ACCESS_ERROR,
                    level=ErrorLevel.WARNING,
                )
            ),
            TemporaryCacheAccessDeniedError,
        ),
        (ChartNotFoundError(), TemporaryCacheResourceNotFoundError),
        (DatasetNotFoundError(), TemporaryCacheResourceNotFoundError),
    ],
)
def test_check_access_maps_exceptions(
    mocker: MockerFixture,
    error: Exception,
    expected: type[Exception],
) -> None:
    """All form-data commands translate authorization and missing-object errors."""
    explore_check = mocker.patch(
        "superset.commands.explore.form_data.utils.explore_check_access",
        side_effect=error,
    )
    with pytest.raises(expected) as excinfo:
        check_access(1, None, DatasourceType.QUERY)
    assert excinfo.value.__cause__ is error
    explore_check.assert_called_once_with(1, None, DatasourceType.QUERY)
