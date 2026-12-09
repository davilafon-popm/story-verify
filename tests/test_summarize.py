import importlib.util
import json
import subprocess
import sys

import pytest

from conftest import ROOT

SCRIPT = ROOT / "scripts" / "summarize.py"
spec = importlib.util.spec_from_file_location("summarize", SCRIPT)
MOD = importlib.util.module_from_spec(spec)
spec.loader.exec_module(MOD)


def rec(story, run, results):
    return {"story": story, "run": run,
            "criteria": [{"n": i + 1, "result": r} for i, r in enumerate(results)]}


def test_counts_and_pass_rate():
    r = MOD.counts(rec("ABC-1", "2026-12-09-1", ["passes", "passes", "fails", "blocked", "not-verifiable"]))
    assert r["criteria"] == 5 and r["passes"] == 2 and r["fails"] == 1
    assert r["pass_rate"] == round(2 / 3, 2)
    assert r["story_issues"] == 1


def test_unknown_result_is_an_error():
    with pytest.raises(ValueError):
        MOD.counts(rec("ABC-1", "r", ["ok"]))


def test_compare_finds_fixed_and_regressed():
    a = rec("ABC-1", "r1", ["fails", "passes", "blocked"])
    b = rec("ABC-1", "r2", ["passes", "fails", "blocked"])
    r = MOD.compare(a, b)
    assert r["fixed"] == [1] and r["regressed"] == [2]
    assert len(r["changed"]) == 2


def test_folder_uses_latest_run(tmp_path):
    d = tmp_path / "main" / "ABC-1"
    d.mkdir(parents=True)
    (d / "2026-12-01-1.json").write_text(json.dumps(rec("ABC-1", "2026-12-01-1", ["fails"])))
    (d / "2026-12-09-1.json").write_text(json.dumps(rec("ABC-1", "2026-12-09-1", ["passes"])))
    r = MOD.folder(tmp_path)
    assert r["stories"] == 1 and r["all_pass"] == 1 and r["with_fails"] == 0


def test_cli(tmp_path):
    f = tmp_path / "r.json"
    f.write_text(json.dumps(rec("ABC-2", "r", ["passes", "ambiguous"])))
    out = subprocess.run([sys.executable, "-I", str(SCRIPT), str(f)], capture_output=True, text=True, check=True)
    assert json.loads(out.stdout)["story_issues"] == 1


def test_results_doc_and_script_agree():
    text = (ROOT / "reference" / "results.md").read_text(encoding="utf-8")
    for r in MOD.RESULTS:
        assert f"`{r}`" in text, r


def test_safety_rules_are_cited_by_every_skill_and_agent():
    files = list((ROOT / "skills").rglob("SKILL.md")) + list((ROOT / "agents").glob("*.md"))
    missing = [f.name if f.parent.name == "agents" else f.parent.name for f in files
               if "reference/safety.md" not in f.read_text(encoding="utf-8")]
    assert missing == [], missing
