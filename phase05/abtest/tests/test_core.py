import numpy as np
import pytest

from abtest.core import boot_ci, compare, p90, perm_test
from abtest.data import SLOWER, make

TODO = pytest.mark.skip(reason="remove this line once core.py is done")


@TODO
def test_boot_ci_brackets_the_estimate():
    a = np.random.default_rng(1).lognormal(5, 0.4, 500)
    lo, hi = boot_ci(a, n=2000)
    assert lo < p90(a) < hi and hi - lo < p90(a) * 0.3


@TODO
def test_perm_test_same_distribution():
    rng = np.random.default_rng(2)
    assert perm_test(rng.lognormal(5, .4, 400), rng.lognormal(5, .4, 400), n=2000) > 0.05


@TODO
def test_perm_test_real_shift():
    rng = np.random.default_rng(3)
    assert perm_test(rng.lognormal(5, .4, 400), rng.lognormal(5.3, .4, 400), n=2000) < 0.01


@TODO
def test_compare_columns():
    r = compare(make(runs=200), "A", "B", n=300)
    assert list(r.columns) == ["job", "p90_a", "p90_b", "change_pct", "p", "regression"]


@TODO
def test_finds_exactly_the_planted_regressions():
    r = compare(make(), "A", "B")
    assert sorted(r.loc[r.regression, "job"]) == sorted(SLOWER)
