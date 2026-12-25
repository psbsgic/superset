
from __future__ import annotations

from typing import Callable

from sqlalchemy.sql.elements import ColumnElement

from superset.db_engine_specs.base import DatabaseCategory
from superset.db_engine_specs.postgres import PostgresBaseEngineSpec


class HologresEngineSpec(PostgresBaseEngineSpec):
    """
    Engine spec for Alibaba Cloud Hologres.

    Hologres is fully compatible with PostgreSQL 11.
    """

    engine = "hologres"
    engine_name = "Hologres"
    default_driver = "psycopg2"

    # `PostgresBaseEngineSpec._extended_aggregations` (MEDIAN/STDDEV_SAMP/VAR_SAMP)
    # is verified against real Postgres behavior, not Hologres's real-time analytics
    # engine; disable it here until someone confirms the same expressions against a
    # live Hologres instance.
    _extended_aggregations: dict[str, Callable[[ColumnElement], ColumnElement]] = {}

    metadata = {
        "description": (
            "Alibaba Cloud Hologres is a real-time interactive analytics service, "
            "fully compatible with PostgreSQL 11."
        ),
        "logo": "hologres.png",
        "homepage_url": "https://www.alibabacloud.com/product/hologres",
        "categories": [
            DatabaseCategory.CLOUD_DATA_WAREHOUSES,
            DatabaseCategory.ANALYTICAL_DATABASES,
            DatabaseCategory.PROPRIETARY,
        ],
        "pypi_packages": ["psycopg2"],
        "connection_string": (
            "postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
        ),
        "parameters": {
            "username": "AccessKey ID of your Alibaba Cloud account",
            "password": "AccessKey secret of your Alibaba Cloud account",
            "host": "Public endpoint of the Hologres instance",
            "port": "Port number of the Hologres instance",
            "database": "Name of the Hologres database",
        },
        "default_port": 80,
        "notes": "Uses the PostgreSQL driver. psycopg2 comes bundled with Superset.",
    }
