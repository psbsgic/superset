import pytest

from superset.daos.dataset import DatasetDAO


@pytest.mark.parametrize(
    "dt_format,valid",
    [
        ("epoch_s", True),
        ("epoch_ms", True),
        ("epoch_us", True),
        ("%Y-%m-%dT%H:%M:%S.%f", True),
        ("%d%m%Y", False),
        ("epoch_ns", False),
    ],
)
def test_validate_python_date_format(dt_format: str, valid: bool) -> None:
    assert DatasetDAO.validate_python_date_format(dt_format) is valid
