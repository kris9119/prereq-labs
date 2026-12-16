"""abtest.core — fill in, then delete the @TODO lines in tests/."""
import numpy as np
import pandas as pd


def p90(a) -> float:
    return float(np.percentile(a, 90))


def boot_ci(a, stat=p90, n=5000, seed=0) -> tuple[float, float]:
    """95 % bootstrap interval of stat(a): resample with replacement n times."""
    raise NotImplementedError  # TODO


def perm_test(a, b, stat=p90, n=5000, seed=0) -> float:
    """Two-sided permutation p-value for stat(b) - stat(a). Never return exactly 0."""
    raise NotImplementedError  # TODO


def compare(df: pd.DataFrame, base: str, new: str, min_pct=5, alpha=0.05, n=2000) -> pd.DataFrame:
    """One row per job: job, p90_a, p90_b, change_pct, p, regression.
    regression = change_pct >= min_pct AND p < alpha / number_of_jobs (Bonferroni)."""
    raise NotImplementedError  # TODO
