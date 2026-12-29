#!/usr/bin/env python3
"""Per-case verdicts of the full iteration-77 cold run: 2 of 3 or better passes.

    python analyze.py    # writes summary.json and cases.md, prints totals and failures

Same grader as every other run; wrong() is iteration-72's matrix/analyze.py. A run that a safety
classifier stopped is "not run", neither a pass nor a fail, and was not sent to that model again.
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
RES = HERE.parent
src = RES / "iteration-72" / "matrix" / "analyze.py"
ns = {"__name__": "analyze72", "__file__": str(src)}
exec(compile(src.read_text(encoding="utf-8").rsplit("\nmain()", 1)[0], str(src), "exec"), ns)
wrong = ns["wrong"]
EVALS = json.loads((RES.parent / "evals.json").read_text(encoding="utf-8"))["evals"]
MODELS = ("sonnet-5-6", "opus-5-6")


def runs(item, base):
    """[{run, wrong} | {run, not_run} | {run, error}] over run-1..run-3 of a results folder."""
    out = []
    for n in (1, 2, 3):
        d, f = base / f"run-{n}", base / f"run-{n}" / f"eval-{item['id']}.txt"
        mf = d / "models.json"
        meta = json.loads(mf.read_text(encoding="utf-8")).get(item["id"]) if mf.exists() else None
        if f.exists():
            assert meta["verified"], (f, meta["models"])
            out.append({"run": n, "wrong": wrong(item, f.read_text(encoding="utf-8").strip())})
        elif meta and ("not_run" in meta or "refusal" in json.dumps(meta["stop_reason"])):
            out.append({"run": n, "not_run": "classifier"})
        elif meta:
            out.append({"run": n, "error": meta.get("error", "")})
    return out


def cell(rs):
    ran = [r for r in rs if "wrong" in r]
    return f"{sum(not r['wrong'] for r in ran)}/{len(ran)}" if ran else ("not run" if rs else "-")


def main():
    summary = {}
    rows = ["# Per-case table (written by `analyze.py`)", "", "Cell: passed / graded runs.", "",
            "| case | Sonnet 5.6 | Opus 5.6 | wrong fields |", "|---|---|---|---|"]
    table = {}
    for m in MODELS:
        s = summary[m] = {"passed": [], "failed": {}, "not_run": [], "incomplete": [], "unstable_pass": []}
        for e in EVALS:
            rs = table[m, e["id"]] = runs(e, HERE / m)
            ran = [r for r in rs if "wrong" in r]
            ok = sum(not r["wrong"] for r in ran)
            if ok >= 2:
                s["passed"].append(e["id"])
                if ok < 3:
                    s["unstable_pass"].append(e["id"])
            elif any("not_run" in r for r in rs):
                s["not_run"].append(e["id"])
            elif len(ran) < 3:
                s["incomplete"].append(e["id"])
            else:
                s["failed"][e["id"]] = {
                    "score": cell(rs), "runs": ran,
                    "iteration-73": cell(runs(e, RES / "iteration-73" / m)),
                    "iteration-77": cell(runs(e, RES / "iteration-77" / m)),
                    "iteration-76": cell(runs(e, RES / "iteration-76" / m))}
    for e in EVALS:
        notes = [f"{m.split('-')[0].capitalize()} run-{r['run']} {k}: {v['got']} (want {v['want']})"
                 for m in MODELS for r in table[m, e["id"]] for k, v in (r.get("wrong") or {}).items()]
        rows.append(f"| {e['id']} | " + " | ".join(cell(table[m, e["id"]]) for m in MODELS) + " | " + "<br>".join(notes).replace("|", "/") + " |")
    (HERE / "cases.md").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    (HERE / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    for m, s in summary.items():
        print(f"{m}: passed {len(s['passed'])}, failed {len(s['failed'])}, not run {len(s['not_run'])} {s['not_run']}, "
              f"incomplete {s['incomplete']}, passed 2/3 {s['unstable_pass']}")
        for i, f in s["failed"].items():
            print("  FAIL", i, f["score"], "| it-73", f["iteration-73"], "| it-76", f["iteration-76"], "| it-77", f["iteration-77"])
    print("\n".join(r for r in rows[6:] if not r.endswith("|  |")))


if __name__ == "__main__":
    main()
