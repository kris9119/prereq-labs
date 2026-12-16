"""logstats CLI:  uv run logstats data/jobs.csv [--out summary.json]"""
import argparse


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Per-job p50/p90 and error counts")
    ap.add_argument("csv")
    ap.add_argument("--out", help="also write the summary as JSON")
    args = ap.parse_args(argv)
    # TODO: load(args.csv) → summarise → print one line per job → write JSON if --out
    #       return 0 on success
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
