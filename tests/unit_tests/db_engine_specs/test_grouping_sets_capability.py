
"""
The ``supports_grouping_sets`` engine capability gates the single-query
GROUPING SETS collapse of the pivot table's per-rollup-level queries (SIP.md,
phase 3). It defaults to False and is opted into by engines with native support.
"""

from superset.db_engine_specs.base import BaseEngineSpec
from superset.db_engine_specs.bigquery import BigQueryEngineSpec
from superset.db_engine_specs.databricks import DatabricksHiveEngineSpec
from superset.db_engine_specs.hive import HiveEngineSpec
from superset.db_engine_specs.postgres import PostgresEngineSpec
from superset.db_engine_specs.presto import PrestoBaseEngineSpec, PrestoEngineSpec
from superset.db_engine_specs.snowflake import SnowflakeEngineSpec
from superset.db_engine_specs.spark import SparkEngineSpec
from superset.db_engine_specs.sqlite import SqliteEngineSpec
from superset.db_engine_specs.trino import TrinoEngineSpec


def test_base_default_is_false() -> None:
    assert BaseEngineSpec.supports_grouping_sets is False
    # SQLite has no GROUPING SETS support and must keep the conservative default.
    assert SqliteEngineSpec.supports_grouping_sets is False
    # The shared Presto/Trino base doesn't opt in itself; each concrete engine
    # (or an explicit override, for the Hive family below) decides.
    assert PrestoBaseEngineSpec.supports_grouping_sets is False


def test_supporting_engines_opt_in() -> None:
    assert PostgresEngineSpec.supports_grouping_sets is True
    assert BigQueryEngineSpec.supports_grouping_sets is True
    assert SnowflakeEngineSpec.supports_grouping_sets is True
    assert PrestoEngineSpec.supports_grouping_sets is True
    assert TrinoEngineSpec.supports_grouping_sets is True


def test_hive_family_explicitly_opts_out() -> None:
    # Hive/Spark/Databricks-Hive extend PrestoEngineSpec but their GROUPING
    # SETS + GROUPING() marker semantics haven't been verified against this
    # query pattern, so they must not silently inherit native support.
    assert HiveEngineSpec.supports_grouping_sets is False
    assert SparkEngineSpec.supports_grouping_sets is False
    assert DatabricksHiveEngineSpec.supports_grouping_sets is False
