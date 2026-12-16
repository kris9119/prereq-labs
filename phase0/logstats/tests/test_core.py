import json

import pytest

from logstats.cli import main
from logstats.core import load, pct, summarise

TODO = pytest.mark.skip(reason="remove this line once core.py / cli.py are done")

CSV = "job,started,ms,status\na,t1,100,ok\na,t2,300,error\nb,t3,50,ok\na,t4,200,ok\n"


@TODO
def test_pct_nearest_rank():
    assert pct(list(range(1, 11)), 0.9) == 9
    assert pct([5], 0.5) == 5
    assert pct([3, 1, 2], 0.5) == 2


@TODO
def test_pct_empty_raises():
    with pytest.raises(ValueError):
        pct([], 0.9)


@TODO
def test_load_converts_ms(tmp_path):
    f = tmp_path / "jobs.csv"
    f.write_text(CSV)
    rows = load(f)
    assert len(rows) == 4 and rows[0]["ms"] == 100 and isinstance(rows[0]["ms"], int)


@TODO
def test_summarise_counts_errors(tmp_path):
    f = tmp_path / "jobs.csv"
    f.write_text(CSV)
    s = summarise(load(f))
    assert list(s) == ["a", "b"]
    assert s["a"] == {"count": 3, "p50": 200, "p90": 300, "errors": 1}


@TODO
def test_cli_writes_json(tmp_path):
    f, out = tmp_path / "jobs.csv", tmp_path / "summary.json"
    f.write_text(CSV)
    assert main([str(f), "--out", str(out)]) == 0
    assert json.loads(out.read_text())["b"]["count"] == 1
