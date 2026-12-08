#!/usr/bin/env python3
"""Derive the Antigravity line per capability row (Rules AG2 and AG3).

    python scripts/derive_antigravity_rows.py            # print the table
    python scripts/derive_antigravity_rows.py --json     # machine-readable
    python scripts/derive_antigravity_rows.py --selftest # unit cases

Input: the `antigravity` section of skill/opencode-evidence.json (Artificial
Analysis rows for Gemini 4 Neon / Carbon / Hydrogen at every picker rung, read
8 Dec 2026, plus the Claude line's own rung rows used only for the coverage test).

There is NO quota number for this arm (Antigravity shows percentages only), so
no value ratio is computed and no share is invented. Selection per cell:

  1. Rung by depth: D <= 1 `low`, D = 2 `high`, D = 3 the model's top evidenced
     rung (Neon and Hydrogen `xhigh`, Carbon `high`). A rung is never interpolated
     and every rung written is one the picker lists.
  2. perf(m) = mean over the row's anchors of m's score at that rung divided by the
     best candidate's score on the anchor (Elo rows: 2 / (1 + 10 ** ((best - m) / 400));
     lower-better rows: best / score; the Omniscience INDEX never feeds perf).
     Same version, same read, same rung rule for every candidate.
  3. A candidate must reach FLOOR = 85% of the best perf.
  4. Candidates with best / perf < TIE = 1.10 are tied: take the cheaper one by the
     vendor-stated order Hydrogen < Carbon (cost n/p, treated as between) < Neon.
  5. `up` = the row's highest-perf candidate (the escalation target after an
     Antigravity shortfall); None where the pick already is it (-> use Claude).
  6. `covers` = the pick is not behind the Claude line on any anchor of the row that
     both publish at the lines' rungs (Sonnet 5.5 `high` at D = 2; Opus 5.5 `xhigh`
     at D = 3 on the flagship list, Sonnet 5.5 `xhigh` off it); Elo rows count
     overlapping 95% intervals as a tie. At least one shared anchor is required.

`scripts/check_antigravity.py` fails unless the SKILL.md table and the policy
mirror equal what this script derives.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "skill" / "opencode-evidence.json"

FLOOR = 0.85
TIE = 1.10
SHORT = {"Gemini 4 Neon": "Neon", "Gemini 4 Carbon": "Carbon", "Gemini 4 Hydrogen": "Hydrogen"}
ROWS = {
    "agentic-code": ["AA Terminal-Bench 4.0", "AA FrontierCode-AA 2.0"],
    "terminal-tool": ["AA Terminal-Bench 4.0"],
    "deep-reasoning": ["AA-HLE-Diamond", "AA-CritPt v2 (Hard)"],
    "knowledge-work": ["AA-Briefcase"],
    "workflow-automation": ["AA AutomationBench-AA"],
    "long-context": ["MLCR-AA (read 8 Dec 2026)"],
    "research-synthesis": ["AA-Omniscience v1.1 accuracy", "AA-Omniscience v1.1 hallucination rate (lower better)"],
    "science": ["AA-HLE-Diamond", "AA-CritPt v2 (Hard)", "AA-Terminal-Bench-Science 0.1"],
    "doc-data-understanding": ["GDP.pdf"],
    "other": ["AA Intelligence Index v5.0.2"],
}
NONRATIO = {"AA-Omniscience v1.1 index"}
FLAGSHIP = {"agentic-code", "terminal-tool", "deep-reasoning", "science", "workflow-automation"}
COLS = ("le1", "2", "3")


def load() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))["antigravity"]


def rung_for(ag: dict, model: str, col: str) -> str:
    if col == "le1":
        return "low"
    if col == "2":
        return "high"
    return ag["models"][model]["top_rung"]


def value(ag: dict, anchor: str, model: str, rung: str):
    v = ag["anchors"][anchor]["values"].get(model, {}).get(rung)
    return v[0] if isinstance(v, list) else v          # Elo rows: [elo, lower, upper]


def perf_of(ag: dict, row: str, col: str) -> dict[str, float]:
    cands = list(ag["models"])
    perf: dict[str, list[float]] = {m: [] for m in cands}
    for a in ROWS[row]:
        if a in NONRATIO:
            continue
        info = ag["anchors"][a]
        vals = {m: value(ag, a, m, rung_for(ag, m, col)) for m in cands}
        vals = {m: v for m, v in vals.items() if v is not None}
        if not vals:
            continue
        if a == "AA-Briefcase":
            best = max(vals.values())
            norm = lambda v, b=best: 2.0 / (1.0 + 10.0 ** ((b - v) / 400.0))   # noqa: E731
        elif info["higher_better"]:
            best = max(vals.values())
            norm = lambda v, b=best: v / b                                      # noqa: E731
        else:
            best = min(vals.values())
            norm = lambda v, b=best: b / v                                      # noqa: E731
        for m, v in vals.items():
            perf[m].append(norm(v))
    return {m: sum(p) / len(p) for m, p in perf.items() if p}


def pick(ag: dict, row: str, col: str):
    perf = perf_of(ag, row, col)
    best = max(perf.values())
    elig = [m for m in perf if perf[m] >= FLOOR * best]
    tied = [m for m in elig if best / perf[m] < TIE]
    chosen = min(tied, key=lambda m: (ag["models"][m]["cost_rank"], -perf[m]))
    top = max(perf, key=lambda m: perf[m])
    up = None if chosen == top else top
    return chosen, up, perf


def claude_line(row: str, col: str):
    if col == "2":
        return "Claude Sonnet 5.5", "high"
    return ("Claude Opus 5.5", "xhigh") if row in FLAGSHIP else ("Claude Sonnet 5.5", "xhigh")


def covers(ag: dict, row: str, col: str, model: str) -> bool:
    if col == "le1":
        return False
    cm, cr = claude_line(row, col)
    shared = 0
    for a in ROWS[row]:
        if a in NONRATIO:
            continue
        info = ag["anchors"][a]
        mine = info["values"].get(model, {}).get(rung_for(ag, model, col))
        theirs = info["claude_reference"].get(cm, {}).get(cr)
        if mine is None or theirs is None:
            continue
        shared += 1
        if isinstance(mine, list):          # Elo [elo, lower, upper]: overlapping intervals are a tie
            if mine[2] < theirs[1] if isinstance(theirs, list) else mine[2] < theirs:
                return False
        elif info["higher_better"]:
            if mine < theirs:
                return False
        elif mine > theirs:
            return False
    return shared >= 1


def derive(ag: dict) -> dict:
    out: dict = {}
    for row in ROWS:
        for col in COLS:
            if col == "le1" and row != "other":
                continue
            m, up, perf = pick(ag, row, col)
            out[(row, col)] = {"model": m, "rung": rung_for(ag, m, col), "up": up,
                               "covers": covers(ag, row, col, m),
                               "perf": {SHORT[k]: round(v, 3) for k, v in perf.items()}}
    return out


def cell_text(v: dict) -> str:
    """The SKILL.md cell: `Carbon ✓ ↑Neon` (model, ✓ = covers the Claude line, ↑ = escalation target)."""
    s = SHORT[v["model"]]
    if v["covers"]:
        s += " ✓"
    if v["up"]:
        s += " ↑" + SHORT[v["up"]]
    return s


TABLE_ROWS = [("`agentic-code`", "agentic-code"), ("`terminal-tool`", "terminal-tool"), ("`deep-reasoning`", "deep-reasoning"),
              ("`knowledge-work`", "knowledge-work"), ("`workflow-automation`", "workflow-automation"),
              ("`long-context`", "long-context"), ("`research-synthesis`", "research-synthesis"), ("`science`", "science"),
              ("`doc-data-understanding`", "doc-data-understanding"), ("anything else", "other")]


def render_table(res: dict) -> list[str]:
    out = ["| Dominant capability | `D = 2` · `high` | `D = 3` · top rung |", "|---|---|---|"]
    for label, row in TABLE_ROWS:
        out.append(f"| {label} | {cell_text(res[(row, '2')])} | {cell_text(res[(row, '3')])} |")
    return out


def le1_text(res: dict) -> str:
    return SHORT[res[("other", "le1")]["model"]]


def selftest() -> list[str]:
    fails = []
    ag = {"models": {"A": {"cost_rank": 1, "top_rung": "high"}, "B": {"cost_rank": 2, "top_rung": "high"},
                     "C": {"cost_rank": 3, "top_rung": "high"}},
          "anchors": {"x": {"higher_better": True, "values": {"A": {"high": 80}, "B": {"high": 90}, "C": {"high": 100}},
                            "claude_reference": {}}}}
    ROWS["_t"] = ["x"]
    try:
        m, up, _ = pick(ag, "_t", "2")           # perf .8 / .9 / 1.0: A is 1.25 below -> not tied; B tied (1.11? no) -> C
        if m != "C":
            fails.append(f"unit1: {m}, want C (A at 1.25x and B at 1.11x are outside the 1.10 band)")
        ag["anchors"]["x"]["values"]["B"]["high"] = 95
        m, up, _ = pick(ag, "_t", "2")           # B is 1.053x below C -> tied; cheaper B wins; up = C
        if (m, up) != ("B", "C"):
            fails.append(f"unit2: {(m, up)}, want (B, C)")
        ag["anchors"]["x"]["values"]["A"]["high"] = 96
        m, up, _ = pick(ag, "_t", "2")           # A, B, C all inside the band: cheapest A
        if m != "A":
            fails.append(f"unit3: {m}, want A (cheapest of the tied)")
        ag["anchors"]["x"]["values"]["A"]["high"] = 50
        ag["anchors"]["x"]["values"]["B"]["high"] = 80
        m, _, _ = pick(ag, "_t", "2")            # A at 50% is below the 85% floor, B at 80% too: C
        if m != "C":
            fails.append(f"unit4: {m}, want C (floor)")
    finally:
        ROWS.pop("_t", None)
    return fails


def main() -> int:
    if "--selftest" in sys.argv:
        fails = selftest()
        print("\n".join(fails) if fails else "AG derive selftest: all cases pass")
        return 1 if fails else 0
    ag = load()
    res = derive(ag)
    if "--table" in sys.argv:
        print(chr(10).join(render_table(res)))
        print("D<=1:", le1_text(res))
        return 0
    if "--json" in sys.argv:
        print(json.dumps({f"{r}|{c}": v for (r, c), v in res.items()}, indent=2, ensure_ascii=False))
        return 0
    for (row, col), v in res.items():
        up = f"  up {SHORT[v['up']]}" if v["up"] else "  up -"
        print(f"{row:24s} D{col:4s} {SHORT[v['model']]:9s} {v['rung']:6s}{up:14s} covers={v['covers']}  {v['perf']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
