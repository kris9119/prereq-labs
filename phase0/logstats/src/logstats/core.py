"""logstats.core — fill in the three functions, then remove the skip lines in tests/."""
from pathlib import Path


def pct(xs: list[int], q: float) -> int:
    """Nearest-rank percentile: pct([1..10], 0.9) == 9. Raise ValueError when xs is empty."""
    raise NotImplementedError  # TODO


def load(path: str | Path) -> list[dict]:
    """Read the CSV into a list of dicts, with "ms" converted to int."""
    raise NotImplementedError  # TODO


def summarise(rows: list[dict]) -> dict:
    """{job: {"count": n, "p50": …, "p90": …, "errors": rows whose status is not "ok"}}, jobs sorted by name."""
    raise NotImplementedError  # TODO
