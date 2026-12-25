"""
`_extended_aggregations` (MEDIAN/STDDEV_SAMP/VAR_SAMP) is verified against
real engine behavior before being enabled -- see `BaseEngineSpec` for the
rationale. `PostgresBaseEngineSpec`/`PostgresEngineSpec`/`MySQLEngineSpec`
subclasses that share SQL dialect helpers with Postgres/MySQL but run a
materially different query engine (a proprietary appliance, a distributed
SQL engine, or an OLAP engine) must not silently inherit that dict: each
verified engine spec opts in explicitly, everything else stays unsupported
until someone verifies it against a live instance.

`SnowflakeEngineSpec` is deliberately absent from this list: it now opts in
explicitly (see `tests/unit_tests/db_engine_specs/test_snowflake.py`'s
`test_extended_aggregation_func_median_uses_native_snowflake_syntax`), its
own documented SQL function reference confirmed for MEDIAN/STDDEV_SAMP/
VAR_SAMP, though not yet against a live Snowflake instance.
"""

from typing import Type

import pytest

from superset.db_engine_specs.base import BaseEngineSpec
from superset.db_engine_specs.cockroachdb import CockroachDbEngineSpec
from superset.db_engine_specs.doris import DorisEngineSpec
from superset.db_engine_specs.greenplum import GreenplumEngineSpec
from superset.db_engine_specs.hana import HanaEngineSpec
from superset.db_engine_specs.hologres import HologresEngineSpec
from superset.db_engine_specs.netezza import NetezzaEngineSpec
from superset.db_engine_specs.oceanbase import OceanBaseEngineSpec
from superset.db_engine_specs.risingwave import RisingWaveDbEngineSpec
from superset.db_engine_specs.starrocks import StarRocksEngineSpec
from superset.db_engine_specs.vertica import VerticaEngineSpec
from superset.db_engine_specs.yugabytedb import YugabyteDBEngineSpec


@pytest.mark.parametrize(
    "spec_cls",
    [
        VerticaEngineSpec,
        NetezzaEngineSpec,
        HanaEngineSpec,
        CockroachDbEngineSpec,
        GreenplumEngineSpec,
        RisingWaveDbEngineSpec,
        YugabyteDBEngineSpec,
        HologresEngineSpec,
        DorisEngineSpec,
        StarRocksEngineSpec,
        OceanBaseEngineSpec,
    ],
)
@pytest.mark.parametrize("aggregate", ["MEDIAN", "STDDEV_SAMP", "VAR_SAMP"])
def test_unverified_postgres_and_mysql_family_specs_reject_extended_aggregations(
    spec_cls: Type[BaseEngineSpec], aggregate: str
) -> None:
    assert spec_cls.get_extended_aggregation_func(aggregate) is None
