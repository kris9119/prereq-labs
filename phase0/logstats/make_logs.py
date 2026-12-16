"""Writes data/jobs.csv — SYNTHETIC job logs (never real work data).  uv run python make_logs.py"""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

JOBS = {"load_employees": 900, "sync_payroll": 2400, "nightly_report": 5200, "refresh_cache": 300}

def main(rows: int = 2000, seed: int = 42) -> Path:
    rnd = random.Random(seed)                      # same file every run
    out = Path("data"); out.mkdir(exist_ok=True)
    p = out / "jobs.csv"
    t = datetime(2026, 1, 5, 1, 0)
    with p.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["job", "started", "ms", "status"])
        for _ in range(rows):
            job = rnd.choice(list(JOBS))
            ms = int(rnd.lognormvariate(0, 0.35) * JOBS[job])
            status = "error" if rnd.random() < 0.03 else "ok"
            t += timedelta(seconds=rnd.randint(5, 90))
            w.writerow([job, t.isoformat(timespec="seconds"), ms, status])
    return p

if __name__ == "__main__":
    print("wrote", main())
