import pandas as pd
import pytest

from jobframe.core import load, per_build, regressions, worst_window

TODO = pytest.mark.skip(reason="remove this line once core.py is done")

RUNS = """build,job,started,ms,status
B1,load,2026-01-05 01:00,100,ok
B1, LOAD ,2026-01-05 01:01,110,ok
B1,sync,2026-01-05 01:02,200,ok
B1,sync,2026-01-05 01:03,n/a,ok
B2,load,2026-01-12 01:00,105,ok
B2,sync,2026-01-12 01:01,300,ok
B2,sync,bad,300,ok
B2,sync,2026-01-12 01:01,300,ok
"""


def files(tmp_path, owners="job,team\nload,hr\nsync,payroll\n"):
    (tmp_path / "runs.csv").write_text(RUNS); (tmp_path / "owners.csv").write_text(owners)
    return str(tmp_path / "runs.csv"), str(tmp_path / "owners.csv")


@TODO
def test_load_cleans_and_joins(tmp_path):
    df = load(*files(tmp_path))
    assert len(df) == 5                                    # n/a, bad date and the duplicate are gone
    assert set(df["job"]) == {"load", "sync"} and df["ms"].dtype.kind in "fi"
    assert df.loc[df.job == "sync", "team"].eq("payroll").all()


@TODO
def test_owner_duplicates_fail(tmp_path):
    with pytest.raises(Exception):
        load(*files(tmp_path, "job,team\nload,hr\nload,other\nsync,payroll\n"))


@TODO
def test_per_build_table(tmp_path):
    t = per_build(load(*files(tmp_path)))
    assert list(t.index) == ["load", "sync"] and list(t.columns) == ["B1", "B2"]


@TODO
def test_regressions(tmp_path):
    assert regressions(load(*files(tmp_path)), "B1", "B2", pct=20) == ["sync"]


@TODO
def test_worst_window():
    t = pd.date_range("2026-01-05 01:00", periods=120, freq="min")
    ms = [100] * 120; ms[60:70] = [900] * 10
    df = pd.DataFrame({"job": "x", "started": t, "ms": ms})
    w = worst_window(df, "x")
    assert pd.Timestamp("2026-01-05 02:05") <= w <= pd.Timestamp("2026-01-05 02:15")
