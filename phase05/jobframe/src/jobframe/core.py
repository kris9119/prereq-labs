"""jobframe.core — fill in the four functions, then delete the @TODO lines in tests/."""
import pandas as pd


def load(runs: str, owners: str) -> pd.DataFrame:
    """Read runs.csv, clean it (job: strip + lower; ms: numeric; started: datetime;
    drop rows with no ms/started; drop duplicates) and LEFT JOIN owners.csv on job.
    The join must fail if owners.csv lists a job twice (validate=...)."""
    raise NotImplementedError  # TODO


def per_build(df: pd.DataFrame) -> pd.DataFrame:
    """Table: one row per job, one column per build, p90 of ms in each cell."""
    raise NotImplementedError  # TODO


def regressions(df: pd.DataFrame, base: str, new: str, pct: float = 20) -> list[str]:
    """Jobs whose p90 in `new` is at least `pct` % worse than in `base`, sorted by name."""
    raise NotImplementedError  # TODO


def worst_window(df: pd.DataFrame, job: str) -> pd.Timestamp:
    """Timestamp where the 10-minute rolling median of ms is highest for this job."""
    raise NotImplementedError  # TODO
