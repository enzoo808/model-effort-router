#!/usr/bin/env python3
"""Derive the `✅ RECOMMENDED AI` badge table by Rule CF1 (capability first, iteration-51).

    python scripts/derive_badges.py             # print the table and the variants
    python scripts/derive_badges.py --table     # the SKILL.md badge table, exactly as shipped
    python scripts/derive_badges.py --json      # machine-readable (the policy mirror's `badge_cells`)
    python scripts/derive_badges.py --markdown  # the long Evidence text (opencode-benchmarks.md §31)
    python scripts/derive_badges.py --selftest  # CF1 unit cases

Inputs (all in skill/opencode-evidence.json, nothing is typed by hand):
  claude        the Claude line's AA rows (AA v5.1.1, read 29 Dec 2026) at the rungs the router writes
  antigravity   Gemini 4 Neon / Carbon / Hydrogen and Gemini Helium at every picker rung (AA v5.1.1); the
                line itself is derive_antigravity_rows.py (Rule AG2)
  anchors       the OpenCode pool's rows (`#1` of the VR1 pair from derive_opencode_rows.py, at its written rung)

Rule CF1, step by step (the four lines that name a model: Claude, Antigravity, OpenCode `#1`, OpenCode Free):
  1. Anchors = the row's own Step 2 anchors (B1) that at least two candidates publish at the rung each line
     runs (same version only). perf(c) = mean over c's anchors of c's score ÷ the best candidate's (Elo rows:
     2 ÷ (1 + 10^((best − m)/400)); lower-better rows best ÷ score; the Omniscience INDEX never feeds perf).
  2. A candidate takes the badge from the fixed order only on a PAIRWISE CLEAN lead: perf >= 1.05 × every other
     AND for every other rated candidate, the lead holds (>= 1.05 ×, same direction) on at least two anchors
     that rate BOTH of them (BD1) with no such shared anchor led by that rival by 1.05.
     When OpenCode Free and OpenCode `#1` run the exact same model and rung (identical twins), they do not
     mutually collapse a clean or `†` lead against the other arms into a tie: OpenCode Free inherits the twin's
     mark against the distinct rivals and sits directly in front of OpenCode.
  3. A lead on one anchor, on one evaluator, on disagreeing anchors, or without >= 2 shared agreeing anchors
     against every rival is a tie at R <= 2 (fixed order OpenCode Free, OpenCode, Antigravity, Claude; Evidence
     says `tie` and names the single-anchor leader in <= 12 words). At R = 3, an unopposed single-anchor lead
     (each rival trailed on at least one shared anchor, none opposing) still decides with `low-confidence` (`†`).
     A candidate with no anchor at all or within 1.05 also ties (fixed order).

`scripts/check_opencode_pool.py` and `scripts/check_antigravity.py` fail unless SKILL.md, the policy mirror
and opencode-benchmarks.md equal what this script derives.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import derive_antigravity_rows as dag  # noqa: E402
import derive_opencode_rows as doc  # noqa: E402

ROOT = HERE.parent
DATA = ROOT / "skill" / "opencode-evidence.json"
POLICY = ROOT / "evals" / "policy" / "routing_policy.json"

LEAD = 1.05
TRAIL = 1.5                                            # Rule TL1: at D = 3, rated perf < best / 1.5 (strict <) cannot take tie/order
ORDER = ["OpenCode Free", "OpenCode", "Antigravity", "Claude"]  # the tie order (FR2 d)
EXTRA = {"knowledge-work": ["GDPval-AA (Elo)"]}        # Step 2 anchors beyond the Antigravity set
# iteration-70: Zapier 1.5.3 and ARC-AGI-2 stay out of the badge until 5.6 rows publish.
OC_ALIAS = {"AA AutomationBench-AA": "AA AutomationBench", "MLCR-AA (new scale)": "MLCR-AA"}
ELO = {"AA-Briefcase", "GDPval-AA (Elo)"}
NONRATIO = {"AA-Omniscience v1.1 index"}
GM1_ROWS = ["agentic-code", "terminal-tool", "deep-reasoning", "research-synthesis", "workflow-automation", "science"]
SONNET_ROWS = {"knowledge-work", "long-context"}  # iteration-70 S-B2: these stay on Sonnet at D=2/D=3
ROW_ORDER = ["agentic-code", "terminal-tool", "deep-reasoning", "knowledge-work", "workflow-automation",
             "long-context", "research-synthesis", "science", "doc-data-understanding", "other"]
COLS = [("2", "le2"), ("3", "le2"), ("2", "3"), ("3", "3")]     # (D, R)
SHORT_ANCHOR = {"AA Terminal-Bench 4.1": "TB 4.1", "AA FrontierCode-AA 2.0": "FrontierCode-AA 2.0",
                "AA-HLE-Diamond": "HLE-Diamond", "AA-CritPt v2 (Hard)": "CritPt v2",
                "AA-Terminal-Bench-Science 0.1": "TB-Science", "AA-Briefcase": "AA-Briefcase",
                "GDPval-AA (Elo)": "GDPval-AA", "AA AutomationBench-AA": "AutomationBench-AA",
                "MLCR-AA (new scale)": "MLCR-AA", "GDP.pdf": "GDP.pdf",
                "AA-Omniscience v1.1 accuracy": "Omniscience accuracy",
                "AA-Omniscience v1.1 hallucination rate (lower better)": "Omniscience hallucination",
                "AA Intelligence Index v5.1.1": "Index v5.1.1"}


def load():
    return (json.loads(DATA.read_text(encoding="utf-8")), json.loads(POLICY.read_text(encoding="utf-8")))


def anchors_of(row: str) -> list[str]:
    return [a for a in dag.ROWS[row] + EXTRA.get(row, []) if a not in NONRATIO]


# ------------------------------------------------------------------ candidate values
def as_tuple(v):
    if v is None:
        return None
    return tuple(v) if isinstance(v, list) else (float(v), None, None)


def claude_value(data: dict, anchor: str, model: str, rung: str):
    return as_tuple(data["claude"]["anchors"].get(anchor, {}).get(model, {}).get(rung))


def ag_value(data: dict, anchor: str, model: str, rung: str):
    return as_tuple(data["antigravity"]["anchors"].get(anchor, {}).get("values", {}).get(model, {}).get(rung))


def oc_value(data: dict, anchor: str, model: str):
    name = OC_ALIAS.get(anchor, anchor)
    if name is None or name not in data["anchors"]:
        return None
    anc = data["anchors"][name]
    v = anc["values"].get(model)
    if not isinstance(v, (int, float)):
        return None
    ci = (anc.get("ci_95") or {}).get(model)
    return (float(v), ci[0], ci[1]) if ci else (float(v), None, None)


def claude_line(row: str, d: str, variant: str = "line"):
    """(model, rung) the Claude line runs (iteration-70 S-B2). variant: line | analysis (D=3 read-only on a flagship tag) | max (Rule M1)."""
    if d == "0":
        return "Claude Sonnet 5.6", "low"
    if d == "1":
        return "Claude Sonnet 5.6", "medium"
    if d == "3" and row in dag.FLAGSHIP and variant != "analysis":
        return "Claude Opus 5.6", "max" if variant == "max" else "xhigh"
    if row in SONNET_ROWS:
        return "Claude Sonnet 5.6", "high" if d == "2" else "xhigh"
    if d == "2":
        return "Claude Opus 5.6", "low"
    return "Claude Opus 5.6", "high"  # D=3 other rows, and D=3 flagship analysis


# ------------------------------------------------------------------ CF1
def ratio(anchor: str, hb: bool, vals: dict[str, tuple]) -> dict[str, float]:
    best = max(v[0] for v in vals.values()) if (hb or anchor in ELO) else min(v[0] for v in vals.values())
    out = {}
    for c, v in vals.items():
        if anchor in ELO:
            out[c] = 2.0 / (1.0 + 10.0 ** ((best - v[0]) / 400.0))
        elif hb:
            out[c] = v[0] / best
        else:
            out[c] = best / v[0]
    return out


def anchor_direction(anchor: str, vals: dict[str, tuple], rat: dict[str, float]):
    """The candidate that leads this anchor by LEAD (intervals must not overlap where both are published), else None."""
    order = sorted(rat, key=lambda c: -rat[c])
    a, b = order[0], order[1]
    if rat[a] < LEAD * rat[b]:
        return None
    va, vb = vals[a], vals[b]
    if anchor in ELO and va[1] is not None and vb[2] is not None and va[1] <= vb[2]:
        return None
    return a


def cf1(cands: dict[str, dict], row: str, anchors: list[str], r: str = "le2", d: str = "2") -> dict:
    """cands: arm -> {"label": str, "get": fn(anchor)->tuple|None}. Returns the verdict."""
    used, perfs = [], {c: [] for c in cands}
    detail = {}
    dirs = {}
    raw_vals = {}
    hbs = {}
    for a in anchors:
        vals = {c: cands[c]["get"](a) for c in cands}
        vals = {c: v for c, v in vals.items() if v is not None}
        if len(vals) < 2:
            continue
        hb = a not in ("AA-Omniscience v1.1 hallucination rate (lower better)",)
        rat = ratio(a, hb, vals)
        used.append(a)
        raw_vals[a] = vals
        hbs[a] = hb
        detail[a] = {c: (vals[c][0], round(rat[c], 3)) for c in vals}
        dirs[a] = anchor_direction(a, vals, rat)
        for c, rate in rat.items():
            perfs[c].append(rate)
    perf = {c: sum(p) / len(p) for c, p in perfs.items() if p}
    res = {"anchors": used, "detail": detail, "perf": {c: round(v, 3) for c, v in perf.items()}, "dirs": dirs}
    trailed = []
    if d == "3" and perf:
        best = max(perf.values())
        # Strict `<`: an arm sitting at exact best / 1.5 (e.g. 40 vs 60) stays eligible (TL1).
        trailed = [c for c in cands if c in perf and perf[c] < best / TRAIL]
    eligible = [c for c in cands if c not in trailed]
    res["trailed"] = trailed
    if len(perf) < len(cands) or not perf:
        res.update(kind="tie", arm=[c for c in ORDER if c in eligible][0], why="unrated", low=False)
        return res
    best = max(perf.values())
    band = [c for c in cands if best / perf[c] < LEAD]
    if len(band) == 1:
        w = band[0]
        agree = sum(1 for a in used if dirs[a] == w)
        against = sum(1 for a in used if dirs[a] not in (None, w))
        pairwise_clean = True
        pairwise_unopposed = True
        any_pair_against = False
        for rival in cands:
            if rival == w:
                continue
            p_agree = 0
            p_against = 0
            for a in used:
                if w in raw_vals[a] and rival in raw_vals[a]:
                    sub_v = {w: raw_vals[a][w], rival: raw_vals[a][rival]}
                    sub_r = ratio(a, hbs[a], sub_v)
                    pd = anchor_direction(a, sub_v, sub_r)
                    if pd == w:
                        p_agree += 1
                    elif pd == rival:
                        p_against += 1
            if p_against > 0:
                any_pair_against = True
            if p_agree < 2 or p_against > 0:
                pairwise_clean = False
            if p_agree < 1 or p_against > 0:
                pairwise_unopposed = False
        if pairwise_clean:
            res.update(kind="lead", arm=w, low=False, why="lead")
        elif r == "3" and agree >= 1 and against == 0 and pairwise_unopposed:
            res.update(kind="lead", arm=w, low=True, why="r3_single")
        else:
            why = "split" if (against > 0 or any_pair_against) else "single"
            res.update(kind="tie", arm=[c for c in ORDER if c in eligible][0], why=why, low=False, leader=w)
    else:
        pool = [c for c in band if c in eligible] or eligible
        # Identical-model twins (FR and OC running the exact same model+rung):
        # if only FR and OC sit in `band` and distinct rivals exist in `cands`, evaluate FR against the distinct
        # rivals (dropping OC) so FR inherits the twin's true lead/†/tie mark directly in front of OC.
        if (len(cands) > 2
                and "OpenCode Free" in cands and "OpenCode" in cands
                and cands["OpenCode Free"]["label"] == cands["OpenCode"]["label"]
                and set(band) == {"OpenCode Free", "OpenCode"}):
            sub = {k: v for k, v in cands.items() if k != "OpenCode"}
            sub_res = cf1(sub, row, anchors, r=r, d=d)
            res.update(kind=sub_res["kind"], arm="OpenCode Free", why=sub_res["why"], low=sub_res["low"], dirs=sub_res["dirs"])
            if "leader" in sub_res:
                res["leader"] = sub_res["leader"]
        else:
            res.update(kind="tie", arm=[c for c in ORDER if c in pool][0], why="band", low=False, band=band)
    return res


# ------------------------------------------------------------------ the table
def cell_for(data, policy, ag_res, row, d, r, variant="line", fr_override: str | None = None):
    col = "right" if (d == "3" or r == "3") else "left"
    pair, _ = doc.vr1_pair(data, policy, row, col, "confidential")
    oc = pair[0]
    oc_rung = {"Hy4": "high", "Hy4 flash": "high", "MiMo-V2.6-Flash": "default", "Step 5": "default"}.get(oc, "max")
    if row in GM1_ROWS and col == "right":
        oc, oc_rung = "Gemini 4 Argon", "high"
    fp = fr_override if fr_override is not None else doc.fr2_pick(data, policy, row, col, "confidential")[0]
    agv = ag_res[(row, d)]
    cm, cr = claude_line(row, d, variant)
    cands = {
        "Claude": {"label": f"{cm} {cr}", "get": lambda a, cm=cm, cr=cr: claude_value(data, a, cm, cr)},
        "Antigravity": {"label": f"{dag.SHORT[agv['model']]} {agv['rung']}",
                        "get": lambda a, m=agv["model"], g=agv["rung"]: ag_value(data, a, m, g)},
        "OpenCode": {"label": f"{oc} {oc_rung}", "get": lambda a, oc=oc: oc_value(data, a, oc)},
    }
    if fp is not None:
        cands["OpenCode Free"] = {"label": f"{fp} max", "get": lambda a, fp=fp: oc_value(data, a, fp)}
    res = cf1(cands, row, anchors_of(row), r=r, d=d)
    res["labels"] = {c: cands[c]["label"] for c in cands}
    res["rank"] = ranking(cands, row, r=r, d=d)
    res["without"] = {g: ranking({c: v for c, v in cands.items() if c != g}, row, r=r, d=d) for g in cands}
    res["cands"] = cands
    res["drop_bad"] = drop_consistency(cands, row, r=r, d=d)
    return res


def browser_cell(data, ag_res, d: str, r: str) -> dict:
    """Rule BR1: browser work as the dominant tag. OpenCode and OpenCode Free are gated; Claude and Antigravity (the AG2
    `anything else` pick) meet on the evidence's `browser` anchors at their run rungs. Nothing published there -> a tie."""
    cm, cr = claude_line("computer-use", d)
    agv = ag_res[("other", "le1" if d in ("0", "1") else d)]
    anc = data["browser"]["anchors"]
    get = lambda m, g: (lambda a: as_tuple(anc[a]["values"].get(m, {}).get(g)))     # noqa: E731
    cands = {"Claude": {"label": f"{cm} {cr}", "get": get(cm, cr)},
             "Antigravity": {"label": f"{dag.SHORT[agv['model']]} {agv['rung']}", "get": get(agv["model"], agv["rung"])}}
    res = cf1(cands, "computer-use", list(anc), r=r, d=d)
    first = (res["arm"], "†" if res["low"] else "=" if res["kind"] == "tie" else "")
    res["rank"] = [first] + [(c, "") for c in cands if c != res["arm"]]
    res["labels"] = {c: cands[c]["label"] for c in cands}
    return res


def ranking(cands: dict, row: str, r: str = "le2", d: str = "2") -> list[tuple[str, str]]:
    """The full order [(arm, mark)]: the CF1 winner of all three, then the CF1 winner of the two left, then the last
    arm (no mark). An arm that drops out (limit reached, gate) is skipped; the first arm left takes the badge."""
    left, out = dict(cands), []
    while len(left) > 1:
        res = cf1(left, row, anchors_of(row), r=r, d=d)
        out.append((res["arm"], "†" if res["low"] else "=" if res["kind"] == "tie" else ""))
        del left[res["arm"]]
    out.extend((c, "") for c in left)
    return out


def drop_consistency(cands: dict, row: str, r: str = "le2", d: str = "2") -> list[str]:
    """Dropping any one arm must give the same winner as the ranking says (first arm left)."""
    bad = []
    full = ranking(cands, row, r=r, d=d)
    for gone in cands:
        sub = {c: v for c, v in cands.items() if c != gone}
        want = next(a for a, _ in full if a != gone)
        got = cf1(sub, row, anchors_of(row), r=r, d=d)["arm"]
        if got != want:
            bad.append("%s without %s: CF1 on the rest gives %s, the ranking says %s" % (row, gone, got, want))
    return bad


def derive(data=None, policy=None):
    if data is None:
        data, policy = load()
    ag_res = dag.derive(data["antigravity"])
    out = {}
    for row in ROW_ORDER:
        for d, r in COLS:
            out[(row, d, r)] = cell_for(data, policy, ag_res, row, d, r)
    return out, ag_res, data, policy


CODE = {"OpenCode Free": "FR", "OpenCode": "OC", "Antigravity": "AG", "Claude": "CL"}
TABLE_COLS = [("2", "le2", "`D = 2`, `R ≤ 2`"), ("2", "3", "`D = 2`, `R = 3`"),
              ("3", "le2", "`D = 3`, `R ≤ 2`"), ("3", "3", "`D = 3`, `R = 3`")]


def rk(v: dict) -> str:
    """`AG † › CL › OC`: the order of the three lines; the mark follows the arm that wins that stage."""
    return " › ".join(CODE[a] + (" " + m if m else "") for a, m in v["rank"])


def mark(res: dict) -> str:
    return res["arm"] + (" †" if res["low"] else " =" if res["kind"] == "tie" else "")


def anchors_text(row: str) -> str:
    names = [SHORT_ANCHOR[a] for a in anchors_of(row)]
    return " · ".join(names)


def variants(data, policy, ag_res):
    """Cells under a variant: the D=3 read-only analysis line (Opus 5.6 `high` on a flagship tag) and Rule M1's `max`
    on the flagship line (D = 3 and R = 3). GM1 (Argon `#1` in the six GM1 rows' right-hand column) is now the default."""
    base = derive(data, policy)[0]
    ana, m1 = {}, {}
    for row in ROW_ORDER:
        for d, r in COLS:
            if d == "3" and row in dag.FLAGSHIP:
                ana[(row, d, r)] = cell_for(data, policy, ag_res, row, d, r, variant="analysis")
                if r == "3":
                    m1[(row, d, r)] = cell_for(data, policy, ag_res, row, d, r, variant="max")
    return base, ana, m1


def check_derived(out, ana, m1) -> list[str]:
    """Structural facts the SKILL.md prose states about the table; each is asserted here, never typed.

    iteration-70 (S-B2 + AG+H): the analysis variant, Rule M1 and arm-dropping no
    longer leave every cell untouched. Each exception below is enumerated with its
    exact derived order (or exact drop message and cell) and documented in the
    SKILL.md badge-table footnote; any other change fails here first.
    """
    bad = []
    for row in ROW_ORDER:
        le2, r3 = out[(row, "3", "le2")], out[(row, "3", "3")]
        if rk(le2) != rk(r3) and not any(m == "†" for _, m in r3["rank"]):
            bad.append("%s: D=3 R<=2 and R=3 differ without an R=3 single-anchor lead" % row)
    ana_exact = {  # analysis changes the first arm (Opus 5.6 `high` in place of the flagship `xhigh`)
        ("agentic-code", "3", "le2"): "FR = › OC = › AG = › CL",
        ("deep-reasoning", "3", "le2"): "AG = › CL › OC › FR",
        ("deep-reasoning", "3", "3"): "AG = › CL › OC › FR",
        ("workflow-automation", "3", "le2"): "FR = › OC = › AG = › CL",
    }
    ana_mark = {  # analysis changes only the leading mark
        ("agentic-code", "3", "3"): "CL † › AG › FR = › OC",
        ("workflow-automation", "3", "3"): "AG † › CL † › OC † › FR",
    }
    for k, v in ana.items():
        if k in ana_exact:
            if rk(v) != ana_exact[k]:
                bad.append("analysis variant in %s: %s, documented %s" % (k, rk(v), ana_exact[k]))
        elif k in ana_mark:
            if rk(v) != ana_mark[k]:
                bad.append("analysis variant mark in %s: %s, documented %s" % (k, rk(v), ana_mark[k]))
        elif rk(v) != rk(out[k]):
            bad.append("analysis variant changes %s: %s -> %s" % (k, rk(out[k]), rk(v)))
    m1_exact = {  # Rule M1 `max` changes the order/first stage only here (iteration-70)
        ("deep-reasoning", "3", "3"): "CL † › AG › OC › FR",
        ("terminal-tool", "3", "3"): "CL † › AG † › OC † › FR",
    }
    for k, v in m1.items():
        if k in m1_exact:
            if rk(v) != m1_exact[k]:
                bad.append("Rule M1 `max` in %s: %s, documented %s" % (k, rk(v), m1_exact[k]))
        elif rk(v) != rk(out[k]):
            bad.append("Rule M1 `max` changes %s: %s -> %s" % (k, rk(out[k]), rk(v)))
    drop_exempt = {  # (source, cell, exact drop_consistency message): Condorcet / masking cases, SKILL.md footnote
        ("out", ("knowledge-work", "2", "3"), "knowledge-work without Claude: CF1 on the rest gives Antigravity, the ranking says OpenCode Free"),
        ("out", ("knowledge-work", "2", "3"), "knowledge-work without Antigravity: CF1 on the rest gives Claude, the ranking says OpenCode Free"),
        ("out", ("knowledge-work", "2", "3"), "knowledge-work without OpenCode: CF1 on the rest gives Antigravity, the ranking says OpenCode Free"),
        ("out", ("research-synthesis", "2", "3"), "research-synthesis without Claude: CF1 on the rest gives OpenCode, the ranking says OpenCode Free"),
        ("out", ("research-synthesis", "2", "le2"), "research-synthesis without Claude: CF1 on the rest gives Antigravity, the ranking says OpenCode Free"),
        ("out", ("terminal-tool", "3", "le2"), "terminal-tool without Claude: CF1 on the rest gives OpenCode Free, the ranking says Antigravity"),
        ("out", ("workflow-automation", "2", "le2"), "workflow-automation without Claude: CF1 on the rest gives OpenCode Free, the ranking says Antigravity"),
        ("out", ("workflow-automation", "3", "le2"), "workflow-automation without Claude: CF1 on the rest gives OpenCode Free, the ranking says Antigravity"),
        ("out", ("other", "3", "le2"), "other without Claude: CF1 on the rest gives OpenCode, the ranking says Antigravity"),
        ("ana", ("agentic-code", "3", "le2"), "agentic-code without Claude: CF1 on the rest gives Antigravity, the ranking says OpenCode Free"),
        ("ana", ("agentic-code", "3", "le2"), "agentic-code without Antigravity: CF1 on the rest gives Claude, the ranking says OpenCode Free"),
        ("ana", ("terminal-tool", "3", "le2"), "terminal-tool without Claude: CF1 on the rest gives OpenCode Free, the ranking says Antigravity"),
    }
    for src_name, cells in (("out", out), ("ana", ana), ("m1", m1)):
        for k, v in cells.items():
            for msg in v["drop_bad"]:
                if (src_name, k, msg) not in drop_exempt:
                    bad.append(msg)
    for k, v in out.items():
        if not 1 <= len(v["rank"]) <= 4:
            bad.append("empty ranking %s" % (k,))
    return bad

def browser_cells(data, ag_res) -> dict:
    return {(d, r): browser_cell(data, ag_res, d, r) for d, r, _ in TABLE_COLS}


def render_table(out: dict, browser: dict | None = None) -> list[str]:
    lines = ["| Dominant capability | %s | Anchors (B1) |" % " | ".join(c[2] for c in TABLE_COLS),
             "|---|" + "---|" * len(TABLE_COLS) + "---|"]
    names = {"other": "anything else"}
    for row in ROW_ORDER:
        if row == "other" and browser is not None:
            lines.append("| `computer-use` (browser) | %s | none comparable (BR1) |" % " | ".join(rk(browser[(d, r)]) for d, r, _ in TABLE_COLS))
        cells = " | ".join(rk(out[(row, d, r)]) for d, r, _ in TABLE_COLS)
        lines.append("| %s | %s | %s |" % (names.get(row, "`%s`" % row), cells, anchors_text(row)))
    return lines


def diff_lines(base, other, label):
    ch = []
    for k, v in other.items():
        if rk(v) != rk(base[k]):
            ch.append("%s D=%s R=%s: %s -> %s" % (k[0], k[1], "≤2" if k[2] == "le2" else "3", rk(base[k]), rk(v)))
    return ch


def markdown(out, ag_res, data, policy) -> list[str]:
    base, ana, m1 = variants(data, policy, ag_res)
    L = ["## 31. The badge table, derived (Rule CF1 + TL1 + FR2, iteration-67)", "",
         "Generated by `python scripts/derive_badges.py --markdown` from the `claude`, `antigravity` and `anchors` sections of "
         "`opencode-evidence.json` (AA v5.1.1 read 29 Dec 2026, score rows publish no interval; MLCR-AA on the new scale for all arms; "
         "Zapier AutomationBench and ARC-AGI-2 excluded until 5.6 rows publish; each model at the rung it writes). "
         "No figure is typed by hand and `scripts/check_antigravity.py` fails if this section drifts. Each cell lists the four lines "
         "(the Claude line, the Antigravity line, OpenCode `#1`, OpenCode Free — each at the rung it runs; where FR equals OpenCode `#1`, FR inherits the twin's mark directly in front of OC), every Step 2 anchor that at least two of "
         "them publish with the score and its ratio to the best, the mean ratio (perf) and the order. Clean `lead` = perf at least "
         "1.05 × every other AND pairwise lead (>= 1.05 ×) on two or more agreeing anchors rating both the winner and each rival with "
         "none opposing (BD1); `†` = `R = 3` unopposed single-anchor lead (`low-confidence`); `=` / `tie` = within 1.05, unrated, or "
         "lacking two shared agreeing anchors against any rival at `R ≤ 2` (fixed order OpenCode Free, OpenCode, Antigravity, Claude, filtered at `D = 3` by Rule TL1: rated candidates with `perf < best / 1.5` cannot take the badge through the fixed order or a single-anchor tie). Official "
         "Terminal-Bench 4.1 uses per-vendor agent harnesses and lists Claude only at `max`, so it serves only as a within-arm sanity "
         "check (pool order DeepSeek 1214 57.0 > Muse Ember 1.1 47.3 > GLM-5.3 41.2 > Hy4 37.9 ≈ GLM-5.3-Flash 37.0 > MiMo-V2.6-Pro 27.0 > Flash 16.1; "
         "Gemini D=3 Neon 61.2 / Carbon 64.5 > Hydrogen 56.4), not a CF1 cross-arm anchor. The order is CF1 run on all four lines, "
         "then on the three left, then two left, so an arm that drops out (a stated limit, a gate) simply skips ahead.", "",
         "Evidence sentences: name the arm that leads, the anchor(s), and `tie` or `low-confidence` as the table says (when `=` had a "
         "single-anchor leader at `R ≤ 2`, name that leader on its anchor in ≤ 12 words); a figure is quoted only from the table below.", ""]
    abbr = {"Claude": "C", "Antigravity": "A", "OpenCode": "O", "OpenCode Free": "F"}
    for row in ROW_ORDER:
        L.append("### `%s`" % ("anything else" if row == "other" else row))
        L.append("")
        L.append("| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |")
        L.append("|---|---|---|---|---|---|---|---|")
        for d, r in COLS:
            v = out[(row, d, r)]
            lab = v["labels"]
            an = "; ".join("%s %s" % (SHORT_ANCHOR[a], " / ".join(
                "%s %s→%s" % (abbr[c], v["detail"][a][c][0], v["detail"][a][c][1]) if c in v["detail"][a] else "%s n/p" % abbr[c]
                for c in ORDER[::-1])) for a in v["anchors"]) or "none published for two lines"
            pf = " / ".join(str(v["perf"].get(c, "n/p")) for c in ("Claude", "Antigravity", "OpenCode", "OpenCode Free"))
            extra = ""
            if v["kind"] == "tie":
                extra = " (first stage: tie; %s leads on single anchor)" % lab[v["leader"]] if v.get("leader") and v["why"] == "single" else \
                        " (first stage: tie; anchors disagree)" if v["why"] == "split" else " (first stage: tie)"
            L.append("| D=%s · R%s | %s | %s | %s | %s | %s | %s | **%s**%s |" % (
                d, "≤2" if r == "le2" else "=3", lab["Claude"], lab["Antigravity"], lab["OpenCode"], lab.get("OpenCode Free", "none"), an, pf, rk(v), extra))
        L.append("")
    L.append("### Variants")
    L.append("")
    for name, o in (("D = 3 read-only analysis on a flagship tag (Claude line Opus 5.6 `high`)", ana),
                    ("Rule M1 (`max` on the flagship line, D = 3 and R = 3)", m1)):
        ch = diff_lines(base, o, name)
        L.append("- **%s**: %s" % (name, "; ".join(ch) if ch else "no cell changes"))
    L.append("")
    return L


def selftest() -> list[str]:
    fails = []
    mk = lambda d: {c: {"label": c, "get": (lambda a, c=c: d[c].get(a))} for c in ORDER if c in d}   # noqa: E731
    t = lambda *x: (float(x[0]), None, None)                                                    # noqa: E731
    r = cf1(mk({"Claude": {"x": t(60)}, "Antigravity": {"x": t(59)}, "OpenCode": {"x": t(40)}}), "r", ["x"], r="le2")
    if r["arm"] != "Antigravity":
        fails.append("unit1: Claude 60 / Antigravity 59 / OpenCode 40 -> the first two tie, fixed order gives Antigravity, got %s" % r)
    r = cf1(mk({"Claude": {"x": t(80)}, "Antigravity": {"x": t(60)}, "OpenCode": {"x": t(40)}}), "r", ["x"], r="le2")
    if (r["arm"], r["kind"], r["low"], r.get("leader")) != ("OpenCode", "tie", False, "Claude"):
        fails.append("unit2a: single-anchor lead at R<=2 -> tie, fixed order gives OpenCode, leader=Claude; got %s" % r)
    r = cf1(mk({"Claude": {"x": t(80)}, "Antigravity": {"x": t(60)}, "OpenCode": {"x": t(40)}}), "r", ["x"], r="3")
    if (r["arm"], r["kind"], r["low"]) != ("Claude", "lead", True):
        fails.append("unit2b: R=3 single measurement still decides -> Claude, lead, low-confidence; got %s" % r)
    r = cf1(mk({"Claude": {"x": t(80), "y": t(80)}, "Antigravity": {"x": t(60), "y": t(60)}, "OpenCode": {"x": t(40), "y": t(40)}}), "r", ["x", "y"], r="le2")
    if (r["arm"], r["kind"], r["low"]) != ("Claude", "lead", False):
        fails.append("unit3: two agreeing anchors -> clean lead Claude without low-confidence; got %s" % r)
    r = cf1(mk({"Claude": {"x": t(80), "y": t(40)}, "Antigravity": {"x": t(40), "y": t(80)}}), "r", ["x", "y"], r="le2")
    if (r["kind"], r["arm"]) != ("tie", "Antigravity"):
        fails.append("unit4a: split anchors tie at R<=2; order puts Antigravity before Claude; got %s" % r)
    r = cf1(mk({"Claude": {"x": t(80), "y": t(40)}, "Antigravity": {"x": t(40), "y": t(80)}}), "r", ["x", "y"], r="3")
    if (r["kind"], r["arm"]) != ("tie", "Antigravity"):
        fails.append("unit4b: disagreeing anchors tie even at R=3; got %s" % r)
    r = cf1(mk({"Claude": {"x": t(80)}, "Antigravity": {"x": t(60)}, "OpenCode": {}}), "r", ["x"], r="le2")
    if (r["kind"], r["arm"]) != ("tie", "OpenCode"):
        fails.append("unit5: an unrated line makes the cell a tie, OpenCode first; got %s" % r)
    r = cf1(mk({"Claude": {"h": t(50)}, "Antigravity": {"h": t(10)}, "OpenCode": {"h": t(25)}}), "r", ["h"], r="3")
    if (r["arm"], r["kind"], r["low"]) != ("Claude", "lead", True):
        fails.append("unit6: R=3 Claude 50 vs 10 / 25 decides with low-confidence; got %s" % r)
    # Pairwise clean-lead tests:
    # unit7a: Claude beats Antigravity cleanly on x & y (2 shared anchors), but OpenCode only publishes x (1 shared anchor) -> tie at R<=2
    r = cf1(mk({"Claude": {"x": t(80), "y": t(80)}, "Antigravity": {"x": t(50), "y": t(50)}, "OpenCode": {"x": t(60)}}), "r", ["x", "y"], r="le2")
    if (r["arm"], r["kind"], r["low"], r.get("leader")) != ("OpenCode", "tie", False, "Claude"):
        fails.append("unit7a: pairwise clean over AG but only 1 shared anchor with OC -> tie, OpenCode first; got %s" % r)
    # unit7b: same as unit7a at R=3 -> Claude decides with low-confidence (†)
    r = cf1(mk({"Claude": {"x": t(80), "y": t(80)}, "Antigravity": {"x": t(50), "y": t(50)}, "OpenCode": {"x": t(60)}}), "r", ["x", "y"], r="3")
    if (r["arm"], r["kind"], r["low"]) != ("Claude", "lead", True):
        fails.append("unit7b: pairwise clean over AG and 1 unopposed shared anchor with OC at R=3 -> Claude low-confidence; got %s" % r)
    # unit7c: Claude leads both Antigravity and OpenCode on both shared anchors -> clean lead
    r = cf1(mk({"Claude": {"x": t(80), "y": t(80)}, "Antigravity": {"x": t(50), "y": t(50)}, "OpenCode": {"x": t(60), "y": t(60)}}), "r", ["x", "y"], r="le2")
    if (r["arm"], r["kind"], r["low"]) != ("Claude", "lead", False):
        fails.append("unit7c: both rivals beaten on 2 shared anchors -> clean lead Claude; got %s" % r)
    # S-B2 (iteration-70): D0 Sonnet low, D1 Sonnet medium; D2 Opus low except
    # knowledge-work/long-context Sonnet high; D3 flagship Opus xhigh (max under M1),
    # D3 other Opus high, D3 knowledge-work/long-context Sonnet xhigh; D3 flagship
    # analysis Opus high. SX1 is gone.
    for row in ROW_ORDER:
        if claude_line(row, "0") != ("Claude Sonnet 5.6", "low"):
            fails.append("sb2: %s at D=0 should be Sonnet 5.6 low, got %s" % (row, claude_line(row, "0")))
        if claude_line(row, "1") != ("Claude Sonnet 5.6", "medium"):
            fails.append("sb2: %s at D=1 should stay Sonnet 5.6 medium, got %s" % (row, claude_line(row, "1")))
        want2 = ("Claude Sonnet 5.6", "high") if row in SONNET_ROWS else ("Claude Opus 5.6", "low")
        if claude_line(row, "2") != want2:
            fails.append("sb2: %s at D=2 should be %s, got %s" % (row, want2, claude_line(row, "2")))
    for row in ("agentic-code", "terminal-tool", "deep-reasoning", "science", "workflow-automation"):
        if claude_line(row, "3") != ("Claude Opus 5.6", "xhigh"):
            fails.append("sb2: flagship %s at D=3 should be Opus 5.6 xhigh, got %s" % (row, claude_line(row, "3")))
        if claude_line(row, "3", variant="analysis") != ("Claude Opus 5.6", "high"):
            fails.append("sb2: flagship %s at D=3 analysis should be Opus 5.6 high, got %s" % (row, claude_line(row, "3", "analysis")))
        if claude_line(row, "3", variant="max") != ("Claude Opus 5.6", "max"):
            fails.append("sb2: flagship %s at D=3 max variant should be Opus 5.6 max, got %s" % (row, claude_line(row, "3", "max")))
    for row in ("knowledge-work", "long-context"):
        if claude_line(row, "3") != ("Claude Sonnet 5.6", "xhigh"):
            fails.append("sb2: %s at D=3 should stay Sonnet 5.6 xhigh, got %s" % (row, claude_line(row, "3")))
    for row in ("research-synthesis", "doc-data-understanding", "other"):
        if claude_line(row, "3") != ("Claude Opus 5.6", "high"):
            fails.append("sb2: %s at D=3 should be Opus 5.6 high, got %s" % (row, claude_line(row, "3")))
    # BR1 (iteration-72): nothing published at the run rungs -> tie, Antigravity first; a comparable row would decide
    ag_fake = {("other", "3"): {"model": "Gemini 4 Neon", "rung": "xhigh"}}
    fake = lambda v: {"browser": {"anchors": {"x": {"values": v}}}}                              # noqa: E731
    r = browser_cell(fake({}), ag_fake, "3", "3")
    if r["rank"] != [("Antigravity", "="), ("Claude", "")] or r["labels"]["Claude"] != "Claude Opus 5.6 xhigh":
        fails.append("br1_empty: want AG = then CL at Opus 5.6 xhigh; got %s" % r)
    r = browser_cell(fake({"Claude Opus 5.6": {"xhigh": 90}, "Gemini 4 Neon": {"xhigh": 60}}), ag_fake, "3", "3")
    if r["rank"][0] != ("Claude", "†"):
        fails.append("br1_rated: a comparable R=3 lead must decide; got %s" % r)
    # TL1 (iteration-55): at D=3, rated candidates with perf < best / 1.5 (strict <) cannot take tie/fixed order
    r = cf1(mk({"Claude": {"x": t(80)}, "Antigravity": {"x": t(60)}, "OpenCode": {"x": t(40)}}), "r", ["x"], r="le2", d="3")
    if (r["arm"], r["kind"], r.get("trailed")) != ("Antigravity", "tie", ["OpenCode"]):
        fails.append("tl1_d3: D=3 OpenCode 0.5 < 1/1.5 must move badge to Antigravity; got %s" % r)
    r = cf1(mk({"Claude": {"x": t(80)}, "Antigravity": {"x": t(60)}, "OpenCode": {"x": t(40)}}), "r", ["x"], r="le2", d="2")
    if (r["arm"], r["kind"], r.get("trailed")) != ("OpenCode", "tie", []):
        fails.append("tl1_d2: D=2 same shape must stay OpenCode; got %s" % r)
    r = cf1(mk({"Claude": {"x": t(80)}, "Antigravity": {"x": t(60)}, "OpenCode": {}}), "r", ["x"], r="le2", d="3")
    if (r["arm"], r["kind"]) != ("OpenCode", "tie"):
        fails.append("tl1_unrated: D=3 unrated OpenCode must stay unchanged (OpenCode); got %s" % r)
    # Boundary (strict `<`): 40 / 60 == 2 / 3 == best / 1.5 -> stays eligible; 39 / 60 == 0.65 < 2 / 3 -> excluded
    r = cf1(mk({"Claude": {"x": t(60)}, "Antigravity": {"x": t(45)}, "OpenCode": {"x": t(40)}}), "r", ["x"], r="le2", d="3")
    if (r["arm"], r["kind"], r.get("trailed")) != ("OpenCode", "tie", []):
        fails.append("tl1_boundary_eq: exact 1.5 ratio (40 vs 60) must stay eligible (strict <); got %s" % r)
    r = cf1(mk({"Claude": {"x": t(60)}, "Antigravity": {"x": t(45)}, "OpenCode": {"x": t(39)}}), "r", ["x"], r="le2", d="3")
    if (r["arm"], r["kind"], r.get("trailed")) != ("Antigravity", "tie", ["OpenCode"]):
        fails.append("tl1_boundary_lt: 39 vs 60 (< best / 1.5) must exclude OpenCode; got %s" % r)
    # FR2 (iteration-67): 4-arm order FR > OC > AG > CL, twin mark inheritance, TL1 on FR
    r = cf1(mk({"Claude": {"x": t(60)}, "Antigravity": {"x": t(60)}, "OpenCode": {"x": t(60)}, "OpenCode Free": {"x": t(60)}}), "r", ["x"], r="le2")
    if (r["arm"], r["kind"]) != ("OpenCode Free", "tie"):
        fails.append("fr2_order: 4-way tie must put OpenCode Free first; got %s" % r)
    # Identical twins (FR == OC) with R=3 single-anchor lead over CL/AG -> FR † (not FR =)
    twins = {
        "Claude": {"label": "CL", "get": lambda a: t(50) if a == "x" else None},
        "Antigravity": {"label": "AG", "get": lambda a: t(50) if a == "x" else None},
        "OpenCode": {"label": "Twin max", "get": lambda a: t(80) if a == "x" else None},
        "OpenCode Free": {"label": "Twin max", "get": lambda a: t(80) if a == "x" else None},
    }
    r = cf1(twins, "r", ["x"], r="3")
    if (r["arm"], r["kind"], r["low"]) != ("OpenCode Free", "lead", True):
        fails.append("fr2_twin_dagger: FR == OC leading at R=3 must inherit † lead; got %s" % r)
    # Identical twins with 2-anchor clean lead -> FR clean lead
    twins2 = {
        "Claude": {"label": "CL", "get": lambda a: t(50)},
        "Antigravity": {"label": "AG", "get": lambda a: t(50)},
        "OpenCode": {"label": "Twin max", "get": lambda a: t(80)},
        "OpenCode Free": {"label": "Twin max", "get": lambda a: t(80)},
    }
    r = cf1(twins2, "r", ["x", "y"], r="le2")
    if (r["arm"], r["kind"], r["low"]) != ("OpenCode Free", "lead", False):
        fails.append("fr2_twin_clean: FR == OC leading on 2 anchors must inherit clean lead; got %s" % r)
    # TL1 at D=3 drops trailing FR while keeping OC eligible
    r = cf1(mk({"Claude": {"x": t(80)}, "Antigravity": {"x": t(75)}, "OpenCode": {"x": t(70)}, "OpenCode Free": {"x": t(40)}}), "r", ["x"], r="le2", d="3")
    if (r["arm"], r["kind"], r.get("trailed")) != ("OpenCode", "tie", ["OpenCode Free"]):
        fails.append("fr2_tl1: D=3 FR 40/80 < 1/1.5 must drop FR and give OC; got %s" % r)
    return fails


BENCH = ROOT / "skill" / "opencode-benchmarks.md"
OPEN, CLOSE = "<!-- derived:badges -->", "<!-- /derived:badges -->"


def derived_block() -> str:
    out, ag_res, data, policy = derive()
    return OPEN + chr(10) + chr(10).join(markdown(out, ag_res, data, policy)).rstrip(chr(10)) + chr(10) + CLOSE


def sync_markdown() -> int:
    """Rewrite the derived block of opencode-benchmarks.md section 31 (the hand-written notes after it stay)."""
    t = BENCH.read_text(encoding="utf-8")
    block = derived_block()
    if OPEN in t:
        i, j = t.index(OPEN), t.index(CLOSE) + len(CLOSE)
        t = t[:i] + block + t[j:]
    else:
        t = t.rstrip(chr(10)) + chr(10) * 2 + block + chr(10)
    BENCH.write_text(t, encoding="utf-8", newline=chr(10))
    print("synced %s (%d bytes of derived text)" % (BENCH.name, len(block.encode("utf-8"))))
    return 0


def main() -> int:
    if "--sync" in sys.argv:
        return sync_markdown()
    if "--selftest" in sys.argv:
        f = selftest()
        print("\n".join(f) if f else "CF1 derive selftest: all cases pass")
        return 1 if f else 0
    out, ag_res, data, policy = derive()
    base, ana, m1 = variants(data, policy, ag_res)
    if "--table" in sys.argv:
        print("\n".join(render_table(out, browser_cells(data, ag_res))))
        return 0
    if "--markdown" in sys.argv:
        print("\n".join(markdown(out, ag_res, data, policy)))
        return 0
    if "--json" in sys.argv:
        print(json.dumps(mirror(out), indent=2, ensure_ascii=False))
        return 0
    print("\n".join(render_table(out, browser_cells(data, ag_res))))
    for e in check_derived(out, ana, m1):
        print("CHECK", e)
    for k, v in out.items():
        print(k, rk(v), v["kind"], v["perf"], v["labels"])
    return 0


def mirror(out: dict) -> dict:
    """The policy mirror's `badge_cells`: arm order per cell as full names plus the leading mark."""
    cols = {("2", "le2"): "d2_r_le_2", ("2", "3"): "d2_r3", ("3", "le2"): "d3_r_le_2", ("3", "3"): "d3_r3"}
    m = {"rows": {}}
    for row in ROW_ORDER:
        m["rows"][row] = {cols[(d, r)]: [[a, k] for a, k in out[(row, d, r)]["rank"]] for d, r, _ in TABLE_COLS}
    return m


if __name__ == "__main__":
    sys.exit(main())
