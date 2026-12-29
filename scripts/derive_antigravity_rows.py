#!/usr/bin/env python3
"""Derive the Antigravity line per capability row (Rule AG2, iteration-48).

    python scripts/derive_antigravity_rows.py            # print the table
    python scripts/derive_antigravity_rows.py --json     # machine-readable
    python scripts/derive_antigravity_rows.py --selftest # unit cases

Input: the `antigravity` section of skill/opencode-evidence.json (Artificial
Analysis rows for Gemini 4 Neon / Carbon / Hydrogen and Gemini Helium at every
picker rung, AA v5.1.1, read 29 Dec 2026). The Claude line's rows live in the `claude` section and are used by
scripts/derive_badges.py only.

There is NO quota number for this arm (Antigravity shows percentages only), so no
value ratio is computed. Selection per cell (iteration-48: depth-class tier matching):

  1. Depth classes match the Claude line (AA Index v5.1.1, 29 Dec 2026;
     Rule AG2 as AG+H, iteration-70). A rung is never interpolated and every
     rung written is one the picker lists:
       - D <= 1: Gemini Helium `low` (fixed by depth rule; CF1 does not
         compare capabilities at D <= 1).
       - D = 2: Gemini Helium `high`, except research-synthesis,
         doc-data-understanding and long-context (Hydrogen `high`: Helium
         does not dominate Hydrogen there; long-context Helium MLCR is n/p).
       - D = 3: best of Gemini 4 Carbon `high` and Gemini 4 Neon `xhigh`,
         except knowledge-work (Gemini Helium `xhigh`).
  2. For D = 3, perf(m) = mean over the row's anchors that both candidates
     publish of m's score at that rung divided by the best candidate's score on
     the anchor (Elo rows: 2 / (1 + 10 ** ((best - m) / 400)); lower-better
     rows: best / score; the Omniscience INDEX never feeds perf).
  3. Highest perf wins (including inside the 1.05 band; Rule AG2, iteration-65).

`scripts/check_antigravity.py` fails unless the SKILL.md table and the policy
mirror equal what this script derives.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "skill" / "opencode-evidence.json"

BAND = 1.05
INDEX = "AA Intelligence Index v5.1.1"
NAME_ORDER = {"Gemini 4 Hydrogen": 0, "Gemini 4 Neon": 1, "Gemini 4 Carbon": 2, "Gemini Helium": 3}
D3_CANDS = ("Gemini 4 Neon", "Gemini 4 Carbon")
SHORT = {"Gemini 4 Neon": "Neon", "Gemini 4 Carbon": "Carbon", "Gemini 4 Hydrogen": "Hydrogen",
         "Gemini Helium": "Helium"}
KEEPIH = {"research-synthesis", "doc-data-understanding", "long-context"}  # iteration-70 AG+H: Helium high does not dominate Hydrogen here
ROWS = {
    "agentic-code": ["AA Terminal-Bench 4.1", "AA FrontierCode-AA 2.0"],
    "terminal-tool": ["AA Terminal-Bench 4.1"],
    "deep-reasoning": ["AA-HLE-Diamond", "AA-CritPt v2 (Hard)"],
    "knowledge-work": ["AA-Briefcase"],
    "workflow-automation": ["AA AutomationBench-AA"],
    "long-context": ["MLCR-AA (new scale)"],
    "research-synthesis": ["AA-Omniscience v1.1 accuracy", "AA-Omniscience v1.1 hallucination rate (lower better)"],
    "science": ["AA-HLE-Diamond", "AA-CritPt v2 (Hard)", "AA-Terminal-Bench-Science 0.1"],
    "doc-data-understanding": ["GDP.pdf"],
    "other": ["AA Intelligence Index v5.1.1"],
}
NONRATIO = {"AA-Omniscience v1.1 index"}
FLAGSHIP = {"agentic-code", "terminal-tool", "deep-reasoning", "science", "workflow-automation", "computer-use"}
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


def perf_of(ag: dict, row: str, col: str, cands: tuple[str, ...] | list[str] | None = None) -> dict[str, float]:
    cands = list(cands) if cands is not None else list(ag["models"])
    perf: dict[str, list[float]] = {m: [] for m in cands}
    for a in ROWS[row]:
        if a in NONRATIO:
            continue
        info = ag["anchors"][a]
        vals = {m: value(ag, a, m, rung_for(ag, m, col)) for m in cands}
        vals = {m: v for m, v in vals.items() if v is not None}
        if len(vals) < 2:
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


def pick(ag: dict, row: str, col: str, cands: tuple[str, ...] | list[str] | None = None):
    perf = perf_of(ag, row, col, cands=cands)
    best = max(perf.values())
    tied = [m for m in perf if best / perf[m] < BAND]
    chosen = max(tied, key=lambda m: (perf[m], -NAME_ORDER[m]))
    return chosen, perf


def derive(ag: dict) -> dict:
    out: dict = {}
    for row in ROWS:
        for col in COLS:
            if col == "le1" and row != "other":
                continue
            if col == "le1":
                out[(row, col)] = {"model": "Gemini Helium", "rung": "low", "perf": {}}
            elif col == "2":
                m2 = "Gemini 4 Hydrogen" if row in KEEPIH else "Gemini Helium"
                out[(row, col)] = {"model": m2, "rung": "high", "perf": {}}
            elif row == "knowledge-work":
                out[(row, col)] = {"model": "Gemini Helium", "rung": "xhigh", "perf": {}}
            else:
                m, perf = pick(ag, row, col, cands=D3_CANDS)
                out[(row, col)] = {"model": m, "rung": rung_for(ag, m, col),
                                   "perf": {SHORT[k]: round(v, 3) for k, v in perf.items()}}
    return out


def cell_text(v: dict) -> str:
    """The SKILL.md cell: the model's short name."""
    return SHORT[v["model"]]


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
    ag = {"models": {"Gemini 4 Neon": {"top_rung": "high", "cost_rank": 2},
                     "Gemini 4 Carbon": {"top_rung": "high", "cost_rank": 3},
                     "Gemini 4 Hydrogen": {"top_rung": "high", "cost_rank": 1}},
          "anchors": {"x": {"higher_better": True, "values": {"Gemini 4 Neon": {"high": 80}, "Gemini 4 Carbon": {"high": 90},
                                                              "Gemini 4 Hydrogen": {"high": 100}}},
                      INDEX: {"higher_better": True, "values": {"Gemini 4 Neon": {"high": 30}, "Gemini 4 Carbon": {"high": 50},
                                                                "Gemini 4 Hydrogen": {"high": 20}}}}}
    ROWS["_t"] = ["x"]
    try:
        m, _ = pick(ag, "_t", "2")            # perf .8 / .9 / 1.0: 1.11x and 1.25x are outside the 1.05 band -> Hydrogen
        if m != "Gemini 4 Hydrogen":
            fails.append(f"unit1: {m}, want Hydrogen (only it is inside the band)")
        ag["anchors"]["x"]["values"]["Gemini 4 Carbon"]["high"] = 96
        m, _ = pick(ag, "_t", "2")            # Carbon .96 is 1.04x below Hydrogen 1.0 -> higher perf (Hydrogen) wins
        if m != "Gemini 4 Hydrogen":
            fails.append(f"unit2: {m}, want Hydrogen (higher perf inside the 1.05 band)")
        ag["anchors"]["x"]["values"]["Gemini 4 Hydrogen"]["high"] = 1
        ag["anchors"]["x"]["values"]["Gemini 4 Neon"]["high"] = 94
        m, _ = pick(ag, "_t", "2")            # Neon .94 vs Carbon .96 (1.021x < 1.05): higher perf (Carbon) wins
        if m != "Gemini 4 Carbon":
            fails.append(f"unit3: {m}, want Carbon (higher perf inside the 1.05 band beats cheaper list price)")
        ag["anchors"]["x"]["values"]["Gemini 4 Hydrogen"]["high"] = 100
        ag["anchors"]["y"] = {"higher_better": True, "values": {"Gemini 4 Hydrogen": {"high": 1}}}
        ROWS["_t"] = ["x", "y"]
        p = perf_of(ag, "_t", "2")            # an anchor only one candidate publishes is skipped
        if abs(p["Gemini 4 Hydrogen"] - 1.0) > 1e-9:
            fails.append("unit4: an anchor published for one candidate must not feed perf")
        ag["anchors"]["x"]["values"]["Gemini 4 Hydrogen"]["high"] = 999
        m, _ = pick(ag, "_t", "3", cands=D3_CANDS)   # D=3 considers Neon and Carbon only (Carbon 96 > Neon 94)
        if m != "Gemini 4 Carbon":
            fails.append(f"unit5: {m}, want Carbon (D=3 ignores Hydrogen)")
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
        print(f"{row:24s} D{col:4s} {SHORT[v['model']]:9s} {v['rung']:6s} {v['perf']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
