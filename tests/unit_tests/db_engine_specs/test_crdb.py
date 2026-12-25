# pylint: disable=unused-argument, import-outside-toplevel, protected-access
from datetime import datetime
from typing import Optional

import pytest

from tests.unit_tests.db_engine_specs.utils import assert_convert_dttm
from tests.unit_tests.fixtures.common import dttm  # noqa: F401


@pytest.mark.parametrize(
    "target_type,expected_result",
    [
        ("Date", "'2019-01-02'"),
        ("TimeStamp", "'2019-01-02 03:04:05'"),
        ("UnknownType", None),
    ],
)
def test_convert_dttm(
    target_type: str,
    expected_result: Optional[str],
    dttm: datetime,  # noqa: F811
) -> None:
    from superset.db_engine_specs.cockroachdb import (
        CockroachDbEngineSpec as spec,  # noqa: N813
    )

    assert_convert_dttm(spec, target_type, expected_result, dttm)


def test_dialect_loads_under_installed_sqlalchemy() -> None:
    """
    ``create_engine`` resolves and imports the ``cockroachdb`` SQLAlchemy
    dialect entry point without connecting anywhere. This is a regression
    test for the ``cockroachdb`` PyPI package (last released 2021, replaced
    by ``sqlalchemy-cockroachdb`` -- see the ``cockroachdb`` extra in
    pyproject.toml): its dialect referenced
    ``sqlalchemy.dialects.postgresql.psycopg2.PGCompiler_psycopg2``, which
    SQLAlchemy 2.0 removed, so merely constructing an engine raised
    ``ImportError`` before any connection was attempted.
    """
    from sqlalchemy import create_engine

    create_engine("cockroachdb://root@localhost:26257/defaultdb?sslmode=disable")
