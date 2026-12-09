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


def test_patterns_groups_by_owner_and_type(tmp_path):
    def r(story, run, crit):
        return {"story": story, "run": run, "app": {"version": "1.0"}, "sprint": "S1", "criteria": crit}
    d = tmp_path / "main"
    (d / "A-1").mkdir(parents=True)
    (d / "A-2").mkdir(parents=True)
    (d / "A-1" / "2026-12-01-1.json").write_text(json.dumps(r("A-1", "2026-12-01-1", [
        {"n": 1, "result": "fails", "defect_type": "D-I18N", "owner": "development", "subject": "sheet titles"},
        {"n": 2, "result": "passes"},
        {"n": 3, "result": "not-verifiable", "defect_type": "S-VAGUE", "owner": "product-owner", "subject": "amount"},
        {"n": 4, "result": "fails", "defect_type": "D-TEXT", "owner": "development", "confidence": "low"}])))
    (d / "A-2" / "2026-12-09-1.json").write_text(json.dumps(r("A-2", "2026-12-09-1", [
        {"n": 5, "result": "partial", "defect_type": "D-I18N", "owner": "development", "subject": "button labels"}])))
    ledger = tmp_path / "qa.jsonl"
    ledger.write_text("\n".join(json.dumps(x) for x in [
        {"qa_item": "Q-9", "point": 1, "story": "A-3", "category": "rule-not-cited", "check": "Q-20", "created": "2026-11-25"},
        {"qa_item": "Q-9", "point": 2, "story": "A-3", "category": "out-of-story-scope"}]) + "\n")
    out = MOD.patterns(d, ledger)
    assert out["runs"] == 2 and out["qa_points"] == 1
    top = out["groups"][0]
    assert (top["owner"], top["type"], top["stories"], top["occurrences"]) == ("development", "D-I18N", 2, 2)
    assert top["first_seen"] == "2026-12-01" and top["last_seen"] == "2026-12-09"
    types = {(g["owner"], g["type"]) for g in out["groups"]}
    assert ("product-owner", "S-VAGUE") in types and ("product-owner", "S-Q-20") in types
    assert ("development", "D-TEXT") not in types  # low confidence does not count
    assert out["by_owner"]["development"] == 2


def test_defect_types_doc_lists_codes_used_by_agents():
    text = (ROOT / "reference" / "defect-types.md").read_text(encoding="utf-8")
    for code in ("D-I18N", "D-ERROR", "D-MARKET", "S-VAGUE", "S-NOT-OBSERVABLE", "E-DATA"):
        assert f"`{code}`" in text, code


def test_defect_codes_match_the_ecosystem():
    import re
    eco = (ROOT / "reference" / "ecosystem.md").read_text(encoding="utf-8")
    local = (ROOT / "reference" / "defect-types.md").read_text(encoding="utf-8")
    pat = r"^\| `([DSE]-[A-Z0-9-]+)` \|"
    assert set(re.findall(pat, eco, re.M)) == set(re.findall(pat, local, re.M))
