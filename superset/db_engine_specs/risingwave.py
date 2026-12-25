from typing import Callable

from sqlalchemy.sql.elements import ColumnElement

from superset.db_engine_specs.base import DatabaseCategory
from superset.db_engine_specs.postgres import PostgresEngineSpec


class RisingWaveDbEngineSpec(PostgresEngineSpec):
    engine = "risingwave"
    engine_name = "RisingWave"
    default_driver = ""
    sqlalchemy_uri_placeholder = (
        "risingwave://user:password@host:port/dbname[?key=value&key=value...]"
    )

    # `PostgresEngineSpec._extended_aggregations` (MEDIAN/STDDEV_SAMP/VAR_SAMP) is
    # verified against real Postgres behavior, not RisingWave's streaming query
    # engine; disable it here until someone confirms the same expressions against
    # a live RisingWave instance.
    _extended_aggregations: dict[str, Callable[[ColumnElement], ColumnElement]] = {}

    metadata = {
        "description": "RisingWave is a distributed streaming database.",
        "logo": "risingwave.svg",
        "homepage_url": "https://risingwave.com/",
        "categories": [
            DatabaseCategory.ANALYTICAL_DATABASES,
            DatabaseCategory.OPEN_SOURCE,
        ],
        "pypi_packages": ["sqlalchemy-risingwave"],
        "connection_string": (
            "risingwave://root@{hostname}:{port}/{database}?sslmode=disable"
        ),
        "default_port": 4566,
        "docs_url": "https://github.com/risingwavelabs/sqlalchemy-risingwave",
    }
