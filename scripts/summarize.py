#!/usr/bin/env python3
"""Summarize story-verify records.

Usage:
  python -I scripts/summarize.py RECORD.json            one record: counts per result
  python -I scripts/summarize.py --compare A.json B.json two runs of the same story
  python -I scripts/summarize.py --folder RECORDS/       latest run per story
  python -I scripts/summarize.py --patterns RECORDS/ [--ledger QA.jsonl]
                                                         defects grouped by owner and type
  python -I scripts/summarize.py --check RECORD.json [...]
                                                         validate records against reference/schemas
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


OWNERS = ("development", "product-owner", "environment")
QA_OWNER = {"story-gap": "product-owner", "rule-not-cited": "product-owner", "development": "development",
            "environment": "environment", "content-data": "environment"}


def patterns(path, ledger=None):
    """Group every non-passing criterion of every run (and QA points) by owner and defect type."""
    groups = {}
    runs = 0
    for f in sorted(pathlib.Path(path).rglob("*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        if "criteria" not in rec:
            continue
        runs += 1
        for cr in rec["criteria"]:
            if cr.get("result") in (None, "passes") or not cr.get("defect_type"):
                continue
            if cr.get("confidence") == "low":
                continue
            owner = cr.get("owner") or "unknown"
            g = groups.setdefault((owner, cr["defect_type"]), {"owner": owner, "type": cr["defect_type"], "occurrences": []})
            g["occurrences"].append({"source": "verify", "story": rec.get("story"), "criterion": cr.get("n"),
                                     "subject": cr.get("subject", ""), "observed": "; ".join(cr.get("observed", []))[:200],
                                     "date": (rec.get("run") or "")[:10], "build": (rec.get("app") or {}).get("version"),
                                     "sprint": rec.get("sprint"), "epic": rec.get("epic")})
    qa_points = 0
    if ledger:
        for line in pathlib.Path(ledger).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            owner = QA_OWNER.get(row.get("category"))
            if not owner or row.get("confidence") == "low":
                continue
            qa_points += 1
            dtype = row.get("defect_type") or ("S-" + (row.get("check") or "UNTYPED") if owner == "product-owner" else "UNTYPED")
            g = groups.setdefault((owner, dtype), {"owner": owner, "type": dtype, "occurrences": []})
            g["occurrences"].append({"source": "qa", "story": row.get("story"), "criterion": None,
                                     "subject": row.get("note", ""), "observed": (row.get("text") or "")[:200],
                                     "date": (row.get("created") or "")[:10], "build": None, "sprint": None,
                                     "qa_item": f"{row.get('qa_item')} p{row.get('point')}"})
    out = []
    for g in groups.values():
        occ = g["occurrences"]
        dates = sorted(o["date"] for o in occ if o["date"])
        out.append({"owner": g["owner"], "type": g["type"], "occurrences": len(occ),
                    "stories": len({o["story"] for o in occ if o["story"]}),
                    "epics": sorted({o["epic"] for o in occ if o.get("epic")}),
                    "sprints": sorted({o["sprint"] for o in occ if o.get("sprint")}),
                    "builds": sorted({o["build"] for o in occ if o.get("build")}),
                    "first_seen": dates[0] if dates else None, "last_seen": dates[-1] if dates else None,
                    "items": occ})
    out.sort(key=lambda g: (-g["stories"], -g["occurrences"]))
    by_owner = {o: sum(g["occurrences"] for g in out if g["owner"] == o) for o in OWNERS}
    return {"runs": runs, "qa_points": qa_points, "by_owner": by_owner, "groups": out}


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("record", nargs="?")
    p.add_argument("--compare", nargs=2, metavar=("A", "B"))
    p.add_argument("--folder")
    p.add_argument("--patterns", metavar="RECORDS")
    p.add_argument("--ledger", help="story-audit QA ledger (JSON Lines), with --patterns")
    p.add_argument("--check", nargs="+", metavar="RECORD", help="validate records against reference/schemas")
    a = p.parse_args(argv)
    if a.check:
        import importlib.util
        spec = importlib.util.spec_from_file_location("schema_check", pathlib.Path(__file__).with_name("schema_check.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        rc = mod.main(["verification-record", *a.check])
        if a.ledger:
            rc |= mod.main(["qa-ledger", a.ledger])
        return rc
    load = lambda f: json.loads(pathlib.Path(f).read_text(encoding="utf-8"))  # noqa: E731
    if a.compare:
        out = compare(load(a.compare[0]), load(a.compare[1]))
    elif a.patterns:
        out = patterns(a.patterns, a.ledger)
    elif a.folder:
        out = folder(a.folder)
    elif a.record:
        out = counts(load(a.record))
    else:
        p.error("give a record, --compare A B, --folder DIR or --patterns DIR")
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
