#!/usr/bin/env python3
"""Per-case matrix over all runs. Lists EVERY wrong field (grade_routing.py stops at the first one).

    python analyze.py        # writes matrix.json, prints markdown tables
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
I72 = HERE.parent
sys.path.insert(0, str(HERE.parents[2]))
sys.dont_write_bytecode = True
import grade_routing as g

# the prompts of these three changed after full/run-1 (PR #57); prompt-fix/run-1 is their first run
CHANGED = {"ter1", "tg3", "big1"}
RUNS = {
    "sonnet": ["full/run-1", "matrix/sonnet-5-6/repeat-1", "matrix/sonnet-5-6/repeat-2"],
    "opus": ["matrix/opus-5-6/run-1", "matrix/opus-5-6/retry"],
    "haiku": ["matrix/haiku-5-5/run-1", "matrix/haiku-5-5/retry"],
}


def wrong(item, out):
    ok, msg = g.grade_one(item, out)
    if ok:
        return {}
    if not any(g.extract_line(out, x) for x in ("Claude", "Antigravity", "OpenCode")) and item.get("expected_recommended"):
        return {"no answer block": {"want": "five lines", "got": "clarifying question" if "?" in out else "other text"}}
    bad = {}
    for label, key, fn in (("Claude", "expected_claude", g.grade_claude), ("Antigravity", "expected_antigravity", g.grade_antigravity),
                           ("OpenCode", "expected_opencode", g.grade_opencode), ("OpenCode Free", "expected_opencode_free", g.grade_opencode_free)):
        if item.get(key):
            line = g.extract_line(out, label)
            try:
                good = fn(item[key], line)[0]
            except Exception:
                good = False
            if not good:
                bad[label] = {"want": item[key], "got": line}
    want, sides = (item.get("expected_recommended") or "").lower(), g.badge_sides(out)
    if want and sides != [want]:
        bad["badge"] = {"want": want, "got": ", ".join(sides) or "none"}
    return bad or {"other": {"want": "", "got": msg}}


def main():
    evals = json.loads((HERE.parents[2] / "evals.json").read_text(encoding="utf-8"))["evals"]
    res = {}
    for model, dirs in RUNS.items():
        for d in dirs:
            metaf = I72 / d / "models.json"
            meta = json.loads(metaf.read_text(encoding="utf-8")) if metaf.exists() else {}
            for e in evals:
                src = "prompt-fix/run-1" if d == "full/run-1" and e["id"] in CHANGED else d
                f = I72 / src / f"eval-{e['id']}.txt"
                if f.exists():
                    res.setdefault(e["id"], {}).setdefault(model, []).append({"run": src, "wrong": wrong(e, f.read_text(encoding="utf-8").strip())})
                elif "not_run" in meta.get(e["id"], {}) or "error" in meta.get(e["id"], {}):
                    res.setdefault(e["id"], {}).setdefault(model, []).append({"run": src, "not_run": True})
    (HERE / "matrix.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    for model, dirs in RUNS.items():
        for n, d in enumerate(dirs):
            rs = [r for c in res.values() for r in c.get(model, []) if r["run"] == d or (n == 0 and r["run"] == "prompt-fix/run-1")]
            ran = [r for r in rs if "wrong" in r]
            if rs:
                print(f"{d}: {sum(not r['wrong'] for r in ran)}/{len(ran)} passed, {len(rs) - len(ran)} not run, badge wrong {sum('badge' in r['wrong'] for r in ran)}")
    print("\n| case | sonnet | opus | haiku | wrong fields |\n|---|---|---|---|---|")
    for e in evals:
        c = res.get(e["id"], {})
        cells, notes = [], []
        for model in RUNS:
            rs = c.get(model, [])
            ran = [r for r in rs if "wrong" in r]
            cells.append(f"{sum(not r['wrong'] for r in ran)}/{len(ran)}" if ran else ("not run" if rs else "-"))
            for r in ran:
                for k, v in r["wrong"].items():
                    notes.append(f"{model[0].upper()} {k}: {v['got']} (want {v['want']})")
        if notes or "not run" in cells:
            uniq = [f"{x} ×{notes.count(x)}" for x in dict.fromkeys(notes)]
            print(f"| {e['id']} | " + " | ".join(cells) + " | " + "<br>".join(uniq) + " |")


main()
