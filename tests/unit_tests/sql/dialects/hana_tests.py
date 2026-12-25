
from superset.sql.dialects.hana import Hana


def test_hana_dialect_registered() -> None:
    """
    Test that the Hana dialect is properly registered.
    """
    from superset.sql.parse import SQLGLOT_DIALECTS

    assert "hana" in SQLGLOT_DIALECTS
    assert SQLGLOT_DIALECTS["hana"] == Hana
