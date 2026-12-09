#!/usr/bin/env python3
"""Summarize story-verify records.

Usage:
  python -I scripts/summarize.py RECORD.json            one record: counts per result
  python -I scripts/summarize.py --compare A.json B.json two runs of the same story
  python -I scripts/summarize.py --folder RECORDS/       latest run per story
"""
import argparse
import json
import pathlib
import sys

RESULTS = ("passes", "fails", "partial", "blocked", "not-verifiable", "ambiguous")


def counts(record):
    c = dict.fromkeys(RESULTS, 0)
    for cr in record.get("criteria", []):
        r = cr.get("result")
        if r not in c:
            raise ValueError(f"criterion {cr.get('n')}: unknown result {r!r}")
        c[r] += 1
    total = sum(c.values())
    verifiable = total - c["not-verifiable"] - c["ambiguous"] - c["blocked"]
    return {"story": record.get("story"), "run": record.get("run"), "criteria": total, **c,
            "pass_rate": round(c["passes"] / verifiable, 2) if verifiable else None,
            "story_issues": c["not-verifiable"] + c["ambiguous"]}


def compare(a, b):
    ra = {cr["n"]: cr.get("result") for cr in a.get("criteria", [])}
    rb = {cr["n"]: cr.get("result") for cr in b.get("criteria", [])}
    changed = [{"n": n, "before": ra.get(n), "after": rb.get(n)}
               for n in sorted(set(ra) | set(rb)) if ra.get(n) != rb.get(n)]
    return {"story": b.get("story") or a.get("story"), "runs": [a.get("run"), b.get("run")],
            "changed": changed, "fixed": [c["n"] for c in changed if c["after"] == "passes"],
            "regressed": [c["n"] for c in changed if c["before"] == "passes"]}


def folder(path):
    latest = {}
    for f in sorted(pathlib.Path(path).rglob("*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        if "criteria" in rec and rec.get("story"):
            latest[rec["story"]] = rec  # sorted names: later dates win
    rows = [counts(r) for r in latest.values()]
    return {"stories": len(rows),
            "all_pass": sum(1 for r in rows if r["criteria"] and r["passes"] == r["criteria"]),
            "with_fails": sum(1 for r in rows if r["fails"] or r["partial"]),
            "with_story_issues": sum(1 for r in rows if r["story_issues"]),
            "rows": rows}


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("record", nargs="?")
    p.add_argument("--compare", nargs=2, metavar=("A", "B"))
    p.add_argument("--folder")
    a = p.parse_args(argv)
    load = lambda f: json.loads(pathlib.Path(f).read_text(encoding="utf-8"))  # noqa: E731
    if a.compare:
        out = compare(load(a.compare[0]), load(a.compare[1]))
    elif a.folder:
        out = folder(a.folder)
    elif a.record:
        out = counts(load(a.record))
    else:
        p.error("give a record, --compare A B or --folder DIR")
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
