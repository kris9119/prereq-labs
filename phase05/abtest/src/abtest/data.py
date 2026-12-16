"""Synthetic builds — provided, not a TODO.  uv run python -m abtest.data"""
from pathlib import Path
import numpy as np
import pandas as pd

JOBS = {"load_employees": 900, "sync_payroll": 2400, "nightly_report": 5200,
        "refresh_cache": 300, "export_ledger": 1500, "index_search": 700}
SLOWER = {"sync_payroll": 1.25, "index_search": 1.25}     # the two real regressions


def make(seed=11, runs=600) -> pd.DataFrame:
    rng = np.random.default_rng(seed); rows = []
    for build in ("A", "B"):
        for job, base in JOBS.items():
            f = SLOWER.get(job, 1.0) if build == "B" else 1.0
            rows += [{"build": build, "job": job, "ms": float(m)} for m in rng.lognormal(np.log(base * f), 0.35, runs)]
    return pd.DataFrame(rows)


if __name__ == "__main__":
    Path("data").mkdir(exist_ok=True); make().to_csv("data/builds.csv", index=False); print("wrote data/builds.csv")
