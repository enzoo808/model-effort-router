#!/usr/bin/env python3
"""Verdicts of the iteration-78 cold run: 2 of 3 or better passes. Writes cases.md and summary.json.

Helpers (runs, cell) are iteration-77-full/analyze.py's; the baseline column is that run.
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
src = HERE.parent / "iteration-77-full" / "analyze.py"
ns = {"__name__": "analyze77", "__file__": str(src)}
exec(compile(src.read_text(encoding="utf-8"), str(src), "exec"), ns)
runs, cell = ns["runs"], ns["cell"]
CASES = [e for e in ns["EVALS"] if (e.get("expected_opencode") or "").startswith("#1 Gemini 4 Argon")]

rows = ["# Per-case table (written by `analyze.py`)", "", "Cell: passed / graded runs, iteration-77-full → iteration-78.", "",
        "| case | Sonnet 5.6 | Opus 5.6 | wrong fields (iteration-78) |", "|---|---|---|---|"]
summary = {m: {"passed": [], "not_passed": {}, "graded_runs": 0, "passed_runs": 0} for m in ns["MODELS"]}
for e in CASES:
    cells, notes = [], []
    for m, s in summary.items():
        rs = runs(e, HERE / m)
        ran = [r for r in rs if "wrong" in r]
        ok = sum(not r["wrong"] for r in ran)
        s["graded_runs"] += len(ran)
        s["passed_runs"] += ok
        if ok >= 2:
            s["passed"].append(e["id"])
        else:
            s["not_passed"][e["id"]] = rs
        cells.append(cell(runs(e, ns["HERE"] / m)) + " → " + cell(rs))
        notes += [f"{m} run-{r['run']} {k}: {v['got']} (want {v['want']})" for r in ran for k, v in r["wrong"].items()]
    rows.append(f"| {e['id']} | " + " | ".join(cells) + " | " + "<br>".join(notes).replace("|", "/") + " |")
(HERE / "cases.md").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
(HERE / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(len(CASES), "cases")
for m, s in summary.items():
    print(m, "passed", len(s["passed"]), "runs", f"{s['passed_runs']}/{s['graded_runs']}", "NOT PASSED", s["not_passed"])
print("\n".join(r for r in rows[6:] if not r.endswith("|  |")))
