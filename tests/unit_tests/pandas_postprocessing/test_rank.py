import numpy as np

from superset.utils import pandas_postprocessing as pp
from tests.unit_tests.fixtures.dataframes import categories_df


def test_rank_should_rank():
    # Here we use np.isclose to avoid "false positives" in != tests
    # Plain
    _categories_df = categories_df.copy(deep=True)
    assert np.isclose(
        pp.rank(_categories_df, "asc_idx")["rank"],
        np.linspace(1.0 / 101.0, 1.0, 101),
        rtol=1e-8,
    ).all()

    # Grouped
    gb = pp.rank(_categories_df, "asc_idx", "dept").groupby("dept")
    res = gb.apply(
        lambda x: np.isclose(
            x.sort_values("rank")["rank"],
            np.linspace(1.0 / len(x), 1.0, len(x)),
            rtol=1e-8,
        ).all()
    )
    assert res.all()


def test_rank_single_cat():
    # Check that reducing the category to one value still holds valid results
    _categories_df = categories_df.copy(deep=True)

    # This was raising up to 6.1.0, see https://github.com/apache/superset/issues/40709
    tmp_df = _categories_df[_categories_df["dept"] == "dept0"].reset_index(drop=True)
    pp.rank(tmp_df, "asc_idx", "dept")

    assert tmp_df["rank"].min() == 1.0 / len(tmp_df)
    assert tmp_df["rank"].max() == 1.0
