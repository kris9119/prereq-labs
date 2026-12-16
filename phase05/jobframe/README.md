# jobframe

Build-over-build latency per job with pandas: clean → join → pivot → flag regressions → find the worst window.

```bash
uv sync
uv run python make_runs.py        # synthetic, with planted mess and 2 planted regressions
uv run pytest -q
```

## Results (fill in from your run)

| Job | p90 B1 (ms) | p90 B2 (ms) | Change | Regression? |
|---|---|---|---|---|
| | | | | |

Cleaning: _N rows dropped (bad ms), N (bad timestamp), N duplicates._
