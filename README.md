# prereq-labs

Small, tested exercises for the fundamentals behind my AI-engineering roadmap — one folder per phase.
Every exercise uses **synthetic data only**.

| Phase | Pack | Exercise | What it shows | Status |
|---|---|---|---|---|
| 0 | Python basics | [`phase0/logstats`](phase0/logstats) | CSV → per-job p50/p90 + errors, installable CLI, 5 pytest tests | ⏳ |
| 0 | Git & GitHub | this repo's PRs | branch → PR → green CI → squash merge → tag `v0.1.0` | ⏳ |
| 0 | Linux & WSL2 | [`phase0/lab-check`](phase0/lab-check) | one-command health check of the local AI lab, shellcheck-clean | ⏳ |

CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs the Python tests and `shellcheck` on every push and pull request.

## Run it

```bash
cd phase0/logstats
uv sync
uv run python make_logs.py          # writes data/jobs.csv (synthetic)
uv run logstats data/jobs.csv --out summary.json
uv run pytest -q

cd ../lab-check && ./lab-check.sh
```

## Agent log

How AI coding tools were used here (and what I checked myself):

| Date | Tool | What it did | What I verified |
|---|---|---|---|
| | | | |
