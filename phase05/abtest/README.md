# abtest

Did build B make a job slower? Per job: p90 change, a permutation p-value (Bonferroni-corrected) and a minimum effect.

```bash
uv sync
uv run python -m abtest.data      # synthetic: two jobs planted 25 % slower
uv run pytest -q
```

## Report (fill in)

| Job | p90 A | p90 B | Change % [95 % CI] | p | Verdict |
|---|---|---|---|---|---|
| | | | | | |
