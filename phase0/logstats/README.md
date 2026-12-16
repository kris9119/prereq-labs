# logstats

Turns a job-log CSV (`job,started,ms,status`) into per-job count, p50, p90 and error count.

```bash
uv sync
uv run python make_logs.py                        # synthetic data → data/jobs.csv
uv run logstats data/jobs.csv --out summary.json
uv run pytest -q
```

## Results

| Job | Runs | p50 (ms) | p90 (ms) | Errors |
|---|---|---|---|---|
| _fill in from your run_ | | | | |

**Percentile method:** nearest rank — the value at position ⌈q·n⌉ of the sorted list.

## Steps

1. Implement `pct`, `load` and `summarise` in `src/logstats/core.py`.
2. Implement `main` in `src/logstats/cli.py` (print one line per job; write JSON with `--out`; return 0).
3. Delete the `@TODO` lines in `tests/test_core.py` → `uv run pytest -q` shows **5 passed**.
4. Ship it through a pull request (see the Git pack): branch, PR, green CI, squash merge, tag `v0.1.0`.
