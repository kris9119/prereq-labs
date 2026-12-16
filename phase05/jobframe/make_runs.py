"""data/runs.csv + data/owners.csv — SYNTHETIC, with some mess on purpose.  uv run python make_runs.py"""
from pathlib import Path
import numpy as np
import pandas as pd

JOBS = {"load_employees": 900, "sync_payroll": 2400, "nightly_report": 5200,
        "refresh_cache": 300, "export_ledger": 1500, "index_search": 700}
SLOWER = {"sync_payroll": 1.3, "index_search": 1.3}      # planted regressions in build B2


def main(seed=7, runs=300):
    rng = np.random.default_rng(seed); rows = []
    for build in ("B1", "B2"):
        t = pd.Timestamp("2026-01-05 01:00") if build == "B1" else pd.Timestamp("2026-01-12 01:00")
        for job, base in JOBS.items():
            f = SLOWER.get(job, 1.0) if build == "B2" else 1.0
            ms = rng.lognormal(np.log(base * f), 0.3, runs)
            starts = t + pd.to_timedelta(np.sort(rng.integers(0, 6 * 3600, runs)), unit="s")
            rows += [{"build": build, "job": job, "started": s, "ms": int(m), "status": "ok"} for s, m in zip(starts, ms)]
    df = pd.DataFrame(rows)
    df.loc[df.sample(20, random_state=1).index, "job"] = df["job"].str.upper() + " "   # messy case/space
    df["ms"] = df["ms"].astype(object); df.loc[df.sample(15, random_state=2).index, "ms"] = "n/a"
    df["started"] = df["started"].astype(str); df.loc[df.sample(5, random_state=3).index, "started"] = "bad"
    df = pd.concat([df, df.head(10)])                                                    # duplicates
    Path("data").mkdir(exist_ok=True)
    df.to_csv("data/runs.csv", index=False)
    pd.DataFrame({"job": list(JOBS), "team": ["hr", "payroll", "reporting", "platform", "finance", "search"]}).to_csv("data/owners.csv", index=False)
    print("wrote data/runs.csv", len(df), "rows")


if __name__ == "__main__":
    main()
