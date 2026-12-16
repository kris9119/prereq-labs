# prereq-labs

Small, tested exercises for the fundamentals behind my AI-engineering roadmap — one folder per phase.
Every exercise uses **synthetic data only**.

| Phase | Pack | Exercise | What it shows | Status |
|---|---|---|---|---|
| 0 | Python basics | [`phase0/logstats`](phase0/logstats) | CSV → per-job p50/p90 + errors, installable CLI, 5 pytest tests | ⏳ |
| 0 | Git & GitHub | this repo's PRs | branch → PR → green CI → squash merge → tag `v0.1.0` | ⏳ |
| 0 | Linux & WSL2 | [`phase0/lab-check`](phase0/lab-check) | one-command health check of the local AI lab, shellcheck-clean | ⏳ |
| 0.5 | NumPy & pandas | [`phase05/jobframe`](phase05/jobframe) | clean → join → pivot: build-over-build p90 per job, worst 10-minute window | ⏳ |
| 0.5 | Linear algebra & calculus | [`phase05/mathcheck`](phase05/mathcheck) | linear regression three ways + a gradient check, numpy only | ⏳ |
| 0.5 | Probability & statistics | [`phase05/abtest`](phase05/abtest) | is build B really slower? bootstrap, permutation test, Bonferroni | ⏳ |
| 0.5 | PyTorch basics | [`phase05/tinytorch`](phase05/tinytorch) | first training loop: SLA-miss classifier, train/validate/checkpoint | ⏳ |

CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs every project's tests (one job each) and `shellcheck` on every push and pull request.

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
