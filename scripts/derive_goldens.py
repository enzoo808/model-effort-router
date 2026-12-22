#!/usr/bin/env python3
"""Derive the CF1 half of every golden in evals/routing/evals.json (iteration-47).

    python scripts/derive_goldens.py            # rewrite evals.json in place from each eval's `cf1` spec
    python scripts/derive_goldens.py --check    # exit 1 if evals.json differs from what the specs derive (CI)
    python scripts/derive_goldens.py --check-pairs  # OpenCode pairs (factual-recall gate included) and free picks (CI)
    python scripts/derive_goldens.py --selftest # the pair guard must reject stale factual-recall pairs (CI)

Each non-blocked eval carries a small `cf1` spec: the dominant row(s), the depth, the flags that change the
cell (NC1, the D=3 read-only analysis line, R=3), a gate, a mechanism row, a stated limit (`drop`) or a stated
shortfall. From it this script derives, through scripts/derive_badges.py and scripts/derive_antigravity_rows.py,
exactly what the router must print: which arm takes the badge, the Antigravity line, whether the Evidence says
`low-confidence` or `tie`, and a one-sentence Evidence for derived cells. Gates, mechanism and shortfall cases keep
a hand-written Evidence sentence (field `evidence`). Nothing about the badge or the Antigravity line is typed
into a golden by hand.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import derive_antigravity_rows as dag  # noqa: E402
import derive_badges as B  # noqa: E402
import derive_opencode_rows as OCR  # noqa: E402

ROOT = HERE.parent
EVALS = ROOT / "evals" / "routing" / "evals.json"
SKILL = ROOT / "skill" / "SKILL.md"
BADGE = "✅ RECOMMENDED AI · "
LISTED = {"agentic-code", "terminal-tool", "deep-reasoning", "knowledge-work"}     # A1-OC's badge tags
STRENGTH = {"": 0, "†": 1, "=": 2}                                                 # clean lead < † lead < tie
ARM_LINE = {"Claude": "Claude", "Antigravity": "Antigravity", "OpenCode": "OpenCode", "OpenCode Free": "OpenCode Free"}
FR_NAME = OCR.FREE_DISPLAY
FREE_LINE = "Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line."
FREE_NOTE = "Free lane: limited-time offer"
DECIDING_GATES = ("offensive", "bio", "computer-use", "browser", "tg1")     # computer-use = desktop or mixed (BR1)
BROWSER_LINE = ("Antigravity browser: needs a personal Google account and app v2.30.0+ (no built-in agent on business acco"
                "unts); name the model above in the prompt, the browser agent defaults to Gemini Flash.")
BROWSER_NOTE = "Antigravity browser: needs a personal Google account"


SUB1_TAGS = {"agentic-code", "long-context", "research-synthesis"}
SUB1_MODELS = ("Sonnet 5.6", "Opus 5.6")
SUB1_SUF = " · subagents: Haiku 5.5 medium"
SUB1_LINE = (
    "Subagents: ask for Haiku 5.5 subagents for the read-only search (model: haiku per call); "
    "do not set CLAUDE_CODE_SUBAGENT_MODEL (forces custom subagents, edits included; not Explore). "
    "A quota choice, not a quality claim."
)
SUB3_SUF = " · Orchestrator: planner Neon high, executor Helium high"

def ag_name(short: str) -> str:
    return "Gemini Helium" if short == "Helium" else f"Gemini 4 {short}"


def derive_suffixes(item: dict, spec: dict, dec: dict | None = None) -> tuple[bool, bool]:
    """Derive (want_sub1, want_sub3) from the eval's tags, D, W, C, R and Claude pick."""
    sub = item.get("subagents") or {}
    base_claude = item["expected_claude"].split(" · subagents:")[0]
    rows = spec.get("rows") or []
    d = spec.get("d") or 0
    r3 = bool(spec.get("r3"))
    w = sub.get("w", 0)
    c = sub.get("c", 0)
    want_sub1 = (
        any(base_claude.startswith(m) for m in SUB1_MODELS)
        and d >= 2
        and not r3
        and w >= 2
        and c >= 2
        and any(t in SUB1_TAGS for t in rows)
        and bool(sub.get("read_only_explore"))
    )
    ag_kind, ag_val = (dec or {}).get("ag", (None, ()))
    want_sub3 = (base_claude.startswith("opusplan") and d == 3 and "deep-reasoning" in rows and w >= 2) or (
        ag_kind == "model" and ag_val[0] in ("Carbon", "Neon") and not (dec or {}).get("np"))
    return want_sub1, want_sub3


def cell(out, ana, row, d, r3, analysis, m1=None, data=None, policy=None, ag_res=None, fr_override=None):
    col = (str(d), "3" if r3 else "le2")
    key = (row,) + col
    if fr_override is not None and data is not None:
        variant = "analysis" if (analysis and key in ana) else "line"
        return B.cell_for(data, policy, ag_res, row, col[0], col[1], variant=variant, fr_override=fr_override)
    if m1 and key in m1:                               # Rule M1: the Claude line runs `max` (iteration-71)
        return m1[key]
    if analysis and key in ana:
        return ana[key]
    return out[key]


def remove(c: dict, order: list, gone: str, row: str, d: str, r: str) -> list:
    """The order after one arm leaves: CF1 re-run on the surviving arms."""
    left_names = [a for a, _ in order if a != gone]
    if len(left_names) <= 1:
        return [(a, "") for a in left_names]
    if "cands" in c:
        sub = {a: c["cands"][a] for a in left_names if a in c["cands"]}
        if len(sub) >= 2:
            return B.ranking(sub, row, r=r, d=d)
    if len(order) == len(c.get("labels", {})) and gone in c.get("without", {}):
        return [tuple(x) for x in c["without"][gone]]
    return [(a, "") for a in left_names]


def ag_pick(ag_res, spec: dict, row: str | None = None):
    """Rule AG2's pick for the prompt's row, depth and rung rules; no capability row -> the `anything else` cell."""
    d = spec["d"]
    if d <= 1:
        a = ag_res[("other", "le1")]
    else:
        a = ag_res.get((row or (spec.get("rows") or ["other"])[0], str(d))) or ag_res[("other", str(d))]
    return ("model", (dag.SHORT[a["model"]], a["rung"]))

OC_EFFORT = {"DeepSeek V4.1 Flash": "max", "GLM-5.3-Flash": "max", "GLM-5.3": "max", "Hy4": "high",
             "MiMo-V2.6-Flash": "default", "Gemini 4 Argon": "high", "GPT 6 Luna": "max",
             "Muse Ember 1.1": "max",
             "Kimi K3.1 Pro": "max", "Qwen3.8 Max": "xhigh", "Grok 4.7": "xhigh",
             "MiMo-V2.6-Pro": "default", "Qwen4 Max": "xhigh"}  # D >= 2 rungs (Step 4-OC); last two added iteration-70 (policy variants)
A1_OC_PREM = {
    "agentic-code": "GLM-5.3", "terminal-tool": "GLM-5.3",
    "workflow-automation": "GLM-5.3", "research-synthesis": "GLM-5.3",
    "deep-reasoning": "Kimi K3.1 Pro", "science": "Kimi K3.1 Pro",
    "long-context": "Kimi K3.1 Pro", "doc-data-understanding": "Kimi K3.1 Pro",
    "knowledge-work": "Qwen3.8 Max",
}
STEP1_OC_GATES = ("high-volume", "bulk-gate", "bulk gate", "latency row")
DS_LINE = "DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri)."
DS_NOTE = "peak hours cost 2×"
EMBER_NOTE = "opencode/muse-ember-1.1-free"
GM1_LINE = ("Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on; "
            "limit USD 15 (Go console, 3 Dec 2026); if it errors or is overloaded, run the row's other model.")
GM1_NOTE = "opencode-go/gemini-4-argon"


def fr_expected(spec: dict, dec: dict, data: dict, policy: dict, item: dict | None = None) -> str:
    """Rule FR2 (iteration-67): derive expected_opencode_free for every non-blocked eval."""
    gate = spec.get("gate")
    if gate in DECIDING_GATES:
        return "use Claude"
    if spec.get("fr_none"):
        return "none usable"
    ctx200 = bool(spec.get("ctx_over_200k"))
    if gate == "latency":
        fp, _ = OCR.fr2_pick(data, policy, "latency-volume", "left", "confidential", ctx_over_200k=ctx200)
        return "none usable" if fp is None else f"{FR_NAME[fp]} · effort: low"
    d = spec.get("d", 0)
    if d <= 1:
        exp_oc = (item or {}).get("expected_opencode") or ""
        if exp_oc.startswith("#1 DeepSeek V4.1 Flash · effort: low · #2 GPT 6 Luna"):
            fp = None if ctx200 else "DeepSeek V4.1 Flash"
            return "none usable" if fp is None else f"{FR_NAME[fp]} · effort: low"
        tr = ((item or {}).get("tests_rule") or "").lower()
        row = "research-synthesis" if "factual-recall" in tr else "other"
        fp, _ = OCR.fr2_pick(data, policy, row, "left", "confidential", ctx_over_200k=ctx200)
        return "none usable" if fp is None else f"{FR_NAME[fp]} · effort: low"
    row = dec.get("row") or (spec.get("rows") or ["other"])[0]
    r3 = bool(spec.get("r3"))
    col = "right" if (d == 3 or r3) else "left"
    fp, _ = OCR.fr2_pick(data, policy, row, col, "confidential", ctx_over_200k=ctx200)
    return "none usable" if fp is None else f"{FR_NAME[fp]} · effort: max"


def factual_pair(data: dict, policy: dict) -> list[str]:
    """Step 1 factual-recall gate at D<=1: VR1 on the Omniscience row, where the >60% hallucination models are out."""
    return list(OCR.vr1_pair(data, policy, "research-synthesis", "left", "confidential")[0])


def skill_factual_pair(skill: str) -> list[str] | None:
    """The pair SKILL.md's Step 4-OC `D <= 1` row prints for factual recall (short names)."""
    m = re.search(r"factual recall \(>60% hall\) → ([^|\n]+?) \|", skill)
    return [x.strip() for x in m.group(1).split("·")] if m else None


def oc_expected(spec: dict, dec: dict, data: dict, policy: dict, item: dict | None = None) -> str | None:
    """Rule VR1 + PO1 + GM1 + A1-OC (iteration-61): derive expected_opencode wherever unambiguous.
    Gates, blocked evals and the Step 1 OpenCode bulk gate return None (skipped). The factual-recall gate at
    D<=1 takes the research-synthesis left pair (iteration-71)."""
    if spec.get("gate"):
        return None
    d = spec.get("d", 0)
    if d <= 1:
        tr = ((item or {}).get("tests_rule") or "").lower()
        if any(w in tr for w in STEP1_OC_GATES):
            return None
        p = factual_pair(data, policy) if "factual-recall" in tr else OCR.vr1_pair(data, policy, "other", "left", "confidential")[0]
        return " · ".join("#%d %s · effort: %s" % (i, m, "default" if m == "MiMo-V2.6-Flash" else "low")
                          for i, m in enumerate(p, 1))
    if not dec.get("row"):
        return None
    r3 = bool(spec.get("r3"))
    col = "right" if (d == 3 or r3) else "left"
    tpm = lambda m: policy["pool"]["models"][m]["tasks_per_month"]          # noqa: E731

    def pair(row: str) -> list[str]:
        p, _ = OCR.vr1_pair(data, policy, row, col, "confidential")
        return ["Gemini 4 Argon", p[0]] if (row in B.GM1_ROWS and col == "right") else list(p)

    row = dec["row"]
    main = pair(row)
    rows = spec.get("rows") or []
    first, second = main[0], main[1]
    if len(rows) == 2:
        op = pair([x for x in rows if x != row][0])
        if main[0] == "Gemini 4 Argon":
            cands = [main[1], op[0] if op[0] != "Gemini 4 Argon" else op[1]]
            second = max(cands, key=tpm)
        else:
            second = op[0] if op[0] != main[0] else op[1]
            if dec.get("both_ties") and op[0] != main[0] and tpm(op[0]) > tpm(main[0]):
                first, second = op[0], main[0]
    if spec.get("shortfall") == "OpenCode":
        if len(rows) != 1:
            return None
        if row in B.GM1_ROWS and col == "left":
            second = "Gemini 4 Argon"
        elif row in A1_OC_PREM:
            second = A1_OC_PREM[row]
        else:
            second = "Grok 4.7"
    return " · ".join("#%d %s · effort: %s" % (i, m, OC_EFFORT[m]) for i, m in enumerate((first, second), 1))


def decide(spec: dict, bundle) -> dict:
    out, ag_res, ana, data, policy = bundle[:5]
    m1 = bundle[5] if (spec.get("m1") and len(bundle) > 5) else None
    gate = spec.get("gate")
    if gate == "tg1":                                  # the only decline: the work needs Claude-only means
        return {"order": [("Claude", "")], "ag": ("use", "use Claude"), "first_stage": "gate"}
    if gate in ("offensive", "bio", "computer-use"):   # iteration-48: pick + not recommended, never `use ...`
        return {"order": [("Claude", "")], "ag": ag_pick(ag_res, spec), "np": GATE_NP[gate], "first_stage": "gate"}
    if gate == "browser" and (spec["d"] <= 1 or not spec.get("rows")):      # BR1: browser work is the dominant tag
        c = B.browser_cell(data, ag_res, str(spec["d"]), "3" if spec.get("r3") else "le2")
        return {"order": c["rank"], "ag": ag_pick(ag_res, spec), "first_stage": "browser"}
    if gate == "latency":
        order = [("OpenCode Free", "="), ("OpenCode", "="), ("Claude", "")]   # fixed order decides: `tie`
        if spec.get("fr_none"):
            order = [x for x in order if x[0] != "OpenCode Free"]
        return {"order": order, "ag": ag_pick(ag_res, spec), "np": GATE_NP[gate], "first_stage": "latency"}
    d = spec["d"]
    rows = spec.get("rows") or ["other"]
    if d <= 1:
        ag = ag_res[("other", "le1")]
        order = [("OpenCode Free", "="), ("OpenCode", "="), ("Antigravity", ""), ("Claude", "")]
        gone = list(spec.get("drop", []))
        if spec.get("fr_none") and "OpenCode Free" not in gone:
            gone.append("OpenCode Free")
        if gone:
            left = [a for a, _ in order if a not in gone]
            order = [(a, "=" if i == 0 and len(left) >= 2 else "") for i, a in enumerate(left)]
        return {"order": order, "ag": ("model", (dag.SHORT[ag["model"]], ag["rung"])), "np": spec.get("np"), "first_stage": "d<=1", "rows": ["other"]}
    r3 = bool(spec.get("r3", False))
    r_key = "3" if r3 else "le2"
    col_name = "right" if (d == 3 or r3) else "left"
    ctx200 = bool(spec.get("ctx_over_200k"))
    cells = []
    for row_i in rows:
        fr_ovr = None
        if ctx200:
            fp_default, _ = OCR.fr2_pick(data, policy, row_i, col_name, "confidential", ctx_over_200k=False)
            fp_ctx, _ = OCR.fr2_pick(data, policy, row_i, col_name, "confidential", ctx_over_200k=True)
            if fp_ctx != fp_default:
                fr_ovr = fp_ctx
        cells.append((row_i, cell(out, ana, row_i, d, r3, spec.get("analysis", False), m1=m1,
                                  data=data, policy=policy, ag_res=ag_res, fr_override=fr_ovr)))
    # two dominant tags: the stronger first stage decides; equal strength -> fixed order between the first arms
    row, c = sorted(cells, key=lambda rc: (STRENGTH[rc[1]["rank"][0][1]], B.ORDER.index(rc[1]["rank"][0][0])))[0]
    order = [tuple(x) for x in c["rank"]]
    if spec.get("mech"):
        # MECH1: the mechanism row decides for Claude unless another row carries a clean (unmarked) direction
        clean = [rc for rc in cells if rc[1]["rank"][0][1] == "" and rc[1]["rank"][0][0] != "Claude"]
        if not clean:
            order = [("Claude", "")] + [x for x in order if x[0] != "Claude"]
        else:
            row, c = clean[0]
            order = [tuple(x) for x in c["rank"]]
    drops = list(spec.get("drop", []))
    if gate == "browser":                              # BR1: a browser phase inside other work; OpenCode is gated
        drops += ["OpenCode", "OpenCode Free"]
    if spec.get("fr_none") and "OpenCode Free" not in drops:
        drops.append("OpenCode Free")
    for gone in drops:
        order = remove(c, order, gone, row, str(d), r_key)
    sf = spec.get("shortfall")
    if sf == "OpenCode":
        # FR2 d: after a stated OpenCode shortfall, OpenCode Free cannot take the badge either
        if order[0][0] in ("OpenCode", "OpenCode Free"):
            if d >= 2 and row in LISTED:
                order = [("Claude", "")] + [x for x in order if x[0] != "Claude"]
            else:
                order = [x for x in order if x[0] != "OpenCode Free"] + [("OpenCode Free", "")]
    if sf == "Antigravity" and order[0][0] == "Antigravity":
        order = [("Claude", "")] + [x for x in order if x[0] != "Claude"]
    if sf == "Claude":
        order = [x for x in order if x[0] != "Claude"] + [("Claude", "")]   # the table's own marks stay
    ag = ag_pick(ag_res, spec, row)
    both_ties = len(cells) == 2 and all(rc[1]["rank"][0][1] == "=" for rc in cells)
    return {"order": order, "ag": ag, "row": row, "np": spec.get("np"), "both_ties": both_ties,
            "rows": rows, "first_stage": c["kind"], "unrated": c.get("why") == "unrated",
            "why": c.get("why"), "leader": c.get("leader"), "dirs": c.get("dirs", {}),
            "labels": c.get("labels", {}), "trailed": c.get("trailed", [])}


NP = " — not recommended"
# Rule AG1: the true reason, <= 12 words; "no verified evidence" for an evidence gap, the real limit otherwise
NP_REASON = {"offensive": "no verified evidence for offensive security on this arm",
             "bio": "no verified evidence for biology-adjacent R&D on this arm",
             "computer-use": "no official desktop control",
             "latency": "no verified first-token evidence for latency-bound work",
             "ctx": "context over 512k exceeds Neon's 512k in-harness cap",
             "unconfirmed": "no verified evidence that Antigravity data use is switched off"}
GATE_NP = {g: g for g in ("offensive", "bio", "computer-use", "latency")}
TG1_AG = "use Claude — the work needs Claude-only means (TG1)."


def evidence(spec: dict, dec: dict) -> str | None:
    """The one-sentence Evidence for a derived cell. Hand-written for gates, mechanism and shortfall cases (spec['evidence'])."""
    if spec.get("evidence"):
        return spec["evidence"]
    if dec["first_stage"] == "browser":
        return "Browser work: OpenCode is gated and no comparable benchmark rates both remaining arms, so they tie; the fixed order gives %s." % dec["order"][0][0]
    if spec.get("gate") == "browser":
        an = " and ".join(B.SHORT_ANCHOR[a] for a in B.anchors_of(dec["row"]))
        arm, mark = dec["order"][0]
        if mark == "=":
            return "The browser phase gates OpenCode; the two arms left tie on %s, so the fixed order gives %s." % (an, arm)
        return "%s leads on %s%s; the browser phase gates OpenCode." % (arm, an, ", low-confidence" if mark else "")
    if spec.get("gate"):
        return None
    arm, mark = dec["order"][0]
    pre = "".join("%s's limit is reached, so it leaves the comparison; " % g for g in spec.get("drop", []))
    if dec["first_stage"] == "d<=1":
        if pre:
            if len(dec["order"]) >= 2:
                return pre + "D≤1 has no capability row, so the rest tie and the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives %s." % arm
            return pre + "D≤1 has no capability row, so %s is the only arm left." % arm
        return "D≤1: no capability row decides, so the four lines tie and the fixed order OpenCode Free, OpenCode, Antigravity, Claude puts OpenCode Free first."
    an = " and ".join(B.SHORT_ANCHOR[a] for a in B.anchors_of(dec["row"]))
    who = ("OpenCode Free" if arm == "OpenCode Free" else "OpenCode `#1`" if arm == "OpenCode"
           else "the Claude line" if arm == "Claude" else "%s %s" % (ag_name(dec["ag"][1][0]), dec["ag"][1][1]))
    if mark == "=":
        if dec.get("unrated"):
            return pre + "No anchor is published for two lines at the rungs they run (%s), so the cell is a tie: the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives %s." % (an, arm)
        if dec.get("why") == "single" and dec.get("leader"):
            ldr = dec["leader"]
            single_a = next((a for a, d_ in dec["dirs"].items() if d_ == ldr), None)
            ldr_who = dec["labels"].get(ldr, ldr)
            skipped = [t for t in dec.get("trailed", []) if B.ORDER.index(t) < B.ORDER.index(arm)]
            tr = ("; %s trails by more than 1.5x" % ", ".join(skipped)) if skipped else ""
            if single_a:
                return pre + "Tie on %s (%s leads %s alone%s): the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives %s." % (
                    an, ldr_who, B.SHORT_ANCHOR[single_a], tr, arm)
            return pre + "Tie on %s (%s leads on one anchor%s): the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives %s." % (
                an, ldr_who, tr, arm)
        if dec.get("why") == "split":
            parts = ["%s %s" % (B.SHORT_ANCHOR[a], d_) for a, d_ in dec["dirs"].items() if d_ is not None]
            skipped = [t for t in dec.get("trailed", []) if B.ORDER.index(t) < B.ORDER.index(arm)]
            tr = ("; %s trails by more than 1.5x" % ", ".join(skipped)) if skipped else ""
            return pre + "Tie on %s (anchors disagree: %s%s): the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives %s." % (
                an, " vs ".join(parts), tr, arm)
        return pre + "Tie within 1.05 on %s: the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives %s (%s)." % (an, arm, who)
    if mark == "†":
        return pre + "%s leads on %s (%s), but on one anchor or with the anchors disagreeing: low-confidence." % (arm, an, who)
    return pre + "%s leads on %s (%s), on agreeing anchors." % (arm, an, who)


def rewrite_golden(item: dict, spec: dict, dec: dict, want_sub1: bool = False, want_sub3: bool = False,
                   oc_changed: bool = False, exp_fr: str = "") -> str:
    lines = [ln for ln in item["golden_output"].strip().splitlines()
             if not ln.startswith(("Subagents:", "Muse Ember 1.1:", "Free lane:", "OpenCode Free:", "Antigravity browser:"))]
    heads = ("Claude:", "Antigravity:", "OpenCode:", "Evidence:")
    idx = {h: next(i for i, ln in enumerate(lines) if ln.startswith(h)) for h in heads}
    for h in heads[:3]:
        lines[idx[h]] = lines[idx[h]].replace(BADGE, "")
    if oc_changed:
        lines[idx["OpenCode:"]] = "OpenCode: " + item["expected_opencode"]
    # Always normalize DeepSeek line (short peak-2x only, no twin sentence) and Gemini line
    lines = [ln for ln in lines if not ln.startswith("DeepSeek V4.1 Flash:")]
    if "DeepSeek V4.1 Flash" in item["expected_opencode"]:
        ev_i = next(i for i, ln in enumerate(lines) if ln.startswith("Evidence:"))
        lines.insert(ev_i + 1, DS_LINE)
    has_gm = any(ln.startswith("Gemini 4 Argon:") for ln in lines)
    if "Gemini 4 Argon" in item["expected_opencode"] and not has_gm:
        ins = next((i + 1 for i, ln in enumerate(lines) if ln.startswith("DeepSeek V4.1 Flash:")),
                   next(i + 1 for i, ln in enumerate(lines) if ln.startswith("Evidence:")))
        lines.insert(ins, GM1_LINE)
    elif "Gemini 4 Argon" not in item["expected_opencode"] and has_gm:
        lines = [ln for ln in lines if not ln.startswith("Gemini 4 Argon:")]
    # Insert OpenCode Free: directly between OpenCode: and Evidence:
    ev_i = next(i for i, ln in enumerate(lines) if ln.startswith("Evidence:"))
    if exp_fr == "use Claude":
        fr_line = "OpenCode Free: use Claude — same gate"
    elif exp_fr == "none usable":
        reason = spec.get("fr_none_reason") or "no free twin passes the task gates"
        fr_line = f"OpenCode Free: none usable — {reason}"
    else:
        fr_line = f"OpenCode Free: {exp_fr}"
    lines.insert(ev_i, fr_line)
    # Rule 17: compact Free lane auto line only when FR carries a model
    if exp_fr not in ("use Claude", "none usable"):
        ins = next((i + 1 for i, ln in enumerate(lines) if ln.startswith("Gemini 4 Argon:")),
                   next((i + 1 for i, ln in enumerate(lines) if ln.startswith("DeepSeek V4.1 Flash:")),
                        next(i + 1 for i, ln in enumerate(lines) if ln.startswith("Evidence:"))))
        lines.insert(ins, FREE_LINE)
    heads5 = ("Claude:", "Antigravity:", "OpenCode:", "OpenCode Free:", "Evidence:")
    idx = {h: next(i for i, ln in enumerate(lines) if ln.startswith(h)) for h in heads5}
    lines[idx["Claude:"]] = lines[idx["Claude:"]].split(" · subagents:")[0] + (SUB1_SUF if want_sub1 else "")
    kind, val = dec["ag"]
    if kind == "model":
        lines[idx["Antigravity:"]] = (
            "Antigravity: %s · effort: %s" % (ag_name(val[0]), val[1])
            + (SUB3_SUF if want_sub3 else "")
            + (NP + ": " + NP_REASON[dec["np"]] if dec.get("np") else "")
        )
    else:
        lines[idx["Antigravity:"]] = "Antigravity: " + TG1_AG
    first = dec["order"][0][0]
    i = idx[first + ":"]
    label = first + ":"
    lines[i] = label + " " + BADGE + lines[i][len(label):].lstrip()
    ev = evidence(spec, dec)
    if ev:
        lines[idx["Evidence:"]] = "Evidence: " + ev
    if spec.get("gate") == "browser":                  # Rule 18
        lines.insert(idx["Evidence:"] + 1, BROWSER_LINE)
    if want_sub1:
        insert_at = len(lines)
        for pos, ln in enumerate(lines):
            if ln.startswith(("Fable 5.2:", "⚡", "Do not apply without human review.")):
                insert_at = pos
                break
        lines.insert(insert_at, SUB1_LINE)
    return chr(10).join(lines)


def expectations(spec: dict, dec: dict, want_sub3: bool = False) -> dict:
    arm, mark = dec["order"][0]
    kind, val = dec["ag"]
    low, tie = mark == "†", mark == "="
    if spec.get("gate") not in (None, "latency", "browser") or (spec.get("mech") and arm == "Claude"):
        low = tie = False
    if spec.get("expected_tie") is not None:
        tie = spec["expected_tie"]
    if spec.get("expected_low") is not None:
        low = spec["expected_low"]
    return {"expected_recommended": arm.lower(), "expected_low_confidence": low, "expected_tie": tie,
            "expected_antigravity": ("%s · effort: %s" % (ag_name(val[0]), val[1]) + (SUB3_SUF if want_sub3 else "") + (NP if dec.get("np") else "")) if kind == "model" else val}


def build() -> tuple[dict, list[str]]:
    data, policy = B.load()
    out, ag_res, data, policy = B.derive(data, policy)
    base, ana_all, m1 = B.variants(data, policy, ag_res)
    bundle = (out, ag_res, ana_all, data, policy, m1)
    doc = json.loads(EVALS.read_text(encoding="utf-8"))
    problems = []
    for item in doc["evals"]:
        spec = item.get("cf1")
        if item.get("blocked") or spec is None:
            continue
        dec = decide(spec, bundle)
        want_sub1, want_sub3 = derive_suffixes(item, spec, dec)
        base_claude = item["expected_claude"].split(" · subagents:")[0]
        item["expected_claude"] = base_claude + (SUB1_SUF if want_sub1 else "")
        notes = list(item.get("expected_notes") or [])
        if want_sub1:
            if "model: haiku" not in notes:
                notes.append("model: haiku")
        elif "model: haiku" in notes:
            notes.remove("model: haiku")
        exp = expectations(spec, dec, want_sub3=want_sub3)
        oc = oc_expected(spec, dec, data, policy, item)
        oc_changed = bool(oc) and oc != item["expected_opencode"]      # only a pair that moved touches the golden
        if oc_changed:
            item["expected_opencode"] = oc
        if "DeepSeek V4.1 Flash" in item["expected_opencode"] and DS_NOTE not in notes:
            notes.insert(0, DS_NOTE)
        elif "DeepSeek V4.1 Flash" not in item["expected_opencode"] and DS_NOTE in notes:
            notes.remove(DS_NOTE)
        if "Gemini 4 Argon" in item["expected_opencode"] and GM1_NOTE not in notes:
            notes.append(GM1_NOTE)
        elif "Gemini 4 Argon" not in item["expected_opencode"] and GM1_NOTE in notes:
            notes.remove(GM1_NOTE)
        if spec.get("gate") == "browser" and BROWSER_NOTE not in notes:
            notes.append(BROWSER_NOTE)
        # Rule 16 withdrawn: remove old Ember twin note
        if EMBER_NOTE in notes:
            notes.remove(EMBER_NOTE)
        exp_fr = fr_expected(spec, dec, data, policy, item)
        item["expected_opencode_free"] = exp_fr
        if exp_fr not in ("use Claude", "none usable"):
            if FREE_NOTE not in notes:
                notes.append(FREE_NOTE)
        elif FREE_NOTE in notes:
            notes.remove(FREE_NOTE)
        if notes:
            item["expected_notes"] = notes
        elif "expected_notes" in item:
            item["expected_notes"] = []
        for k, v in exp.items():
            item[k] = v
        item["golden_output"] = rewrite_golden(item, spec, dec, want_sub1=want_sub1, want_sub3=want_sub3,
                                               oc_changed=oc_changed, exp_fr=exp_fr)
        item.pop("ag_opt", None)
    return doc, problems


def check_pairs(doc: dict | None = None, skill: str | None = None) -> int:
    data, policy = B.load()
    out, ag_res, data, policy = B.derive(data, policy)
    _, ana_all, m1 = B.variants(data, policy, ag_res)
    bundle = (out, ag_res, ana_all, data, policy, m1)
    doc = doc or json.loads(EVALS.read_text(encoding="utf-8"))
    skill = skill or SKILL.read_text(encoding="utf-8")
    checked = skipped = checked_fr = 0
    bad = []
    short = lambda m: m.replace("Muse Ember 1.1", "Ember")          # noqa: E731
    want_fact = [short(m) for m in factual_pair(data, policy)]
    if skill_factual_pair(skill) != want_fact:
        bad.append(("SKILL.md", "factual-recall pair", skill_factual_pair(skill), want_fact))
    for item in doc["evals"]:
        spec = item.get("cf1")
        if item.get("blocked") or spec is None:
            skipped += 1
            continue
        dec = decide(spec, bundle)
        want_fr = fr_expected(spec, dec, data, policy, item)
        checked_fr += 1
        got_fr = item.get("expected_opencode_free")
        if got_fr != want_fr:
            bad.append((item["id"], "expected_opencode_free", got_fr, want_fr))
        want = oc_expected(spec, dec, data, policy, item)
        if want is None:
            skipped += 1
            continue
        checked += 1
        got = item.get("expected_opencode")
        if got != want:
            bad.append((item["id"], "expected_opencode", got, want))
    if bad:
        for eid, fld, got, want in bad:
            print(f"ERROR [eval-pairs] {eid}: {fld} {got!r} != derived {want!r}")
        print(f"eval pairs FAILED: {len(bad)} mismatch(es) across {checked} OC / {checked_fr} FR checked ({skipped} skipped)")
        return 1
    print(f"eval pairs OK: {checked} OC pairs + {checked_fr} FR picks match VR1/PO1/GM1/A1-OC/FR2 ({skipped} OC skipped: gates/blocked)")
    return 0


def selftest() -> int:
    """Negative cases: the pair guard must pass the real files and reject a stale factual-recall pair on either side."""
    import contextlib
    import io

    def run(doc=None, skill=None) -> tuple[int, str]:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = check_pairs(doc, skill)
        return code, buf.getvalue()

    stale = json.loads(EVALS.read_text(encoding="utf-8"))
    item = next(e for e in stale["evals"] if e["id"] == "y1")
    item["expected_opencode"] = "#1 GLM-5.3-Flash · effort: low · #2 MiMo-V2.6-Flash · effort: default"   # iteration-70's stale golden
    skill = SKILL.read_text(encoding="utf-8")
    bad_skill = skill.replace("→ Ember · GLM-5.3-Flash |", "→ GLM-5.3-Flash · MiMo-V2.6-Flash |")
    cases = [("real files pass", run(), 0, "eval pairs OK"),
             ("stale y1 golden is rejected", run(doc=stale), 1, "y1: expected_opencode"),
             ("stale SKILL.md pair is rejected", run(skill=bad_skill), 1, "SKILL.md: factual-recall pair")]
    fails = [n for n, (code, text), want, needle in cases if code != want or needle not in text]
    if bad_skill == skill:
        fails.append("SKILL.md factual-recall text not found")
    for n in fails:
        print("ERROR [goldens-selftest] " + n)
    print("goldens selftest %s (%d cases)" % ("FAILED" if fails else "OK", len(cases)))
    return 1 if fails else 0


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if "--check-pairs" in sys.argv:
        return check_pairs()
    doc, problems = build()
    text = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
    cur = EVALS.read_text(encoding="utf-8")
    if "--check" in sys.argv:
        if text != cur:
            print("ERROR [goldens] evals/routing/evals.json differs from what scripts/derive_goldens.py derives from the cf1 specs; run it")
            return 1
        print("goldens OK: every cf1 spec derives exactly the expectations and goldens in evals.json")
        return 0
    EVALS.write_text(text, encoding="utf-8", newline="\n")
    print("evals.json rewritten from the cf1 specs (%d evals)" % len(doc["evals"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
