#!/usr/bin/env python3
"""Derive the CF1 half of every golden in evals/routing/evals.json (iteration-47).

    python scripts/derive_goldens.py            # rewrite evals.json in place from each eval's `cf1` spec
    python scripts/derive_goldens.py --check    # exit 1 if evals.json differs from what the specs derive (CI)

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
BADGE = "✅ RECOMMENDED AI · "
LISTED = {"agentic-code", "terminal-tool", "deep-reasoning", "knowledge-work"}     # A1-OC's badge tags
STRENGTH = {"": 0, "†": 1, "=": 2}                                                 # clean lead < † lead < tie
ARM_LINE = {"Claude": "Claude", "Antigravity": "Antigravity", "OpenCode": "OpenCode"}


SUB1_TAGS = {"agentic-code", "long-context", "research-synthesis"}
SUB1_MODELS = ("Sonnet 5.5", "Opus 5.5")
SUB1_SUF = " · subagents: Haiku 5.5 medium"
SUB1_LINE = (
    "Subagents: ask for Haiku 5.5 subagents for the read-only search (model: haiku per call); "
    "do not set CLAUDE_CODE_SUBAGENT_MODEL (forces custom subagents, edits included; not Explore). "
    "A quota choice, not a quality claim."
)
SUB3_SUF = " · Orchestrator: planner Neon high, executor Hydrogen high"


def derive_suffixes(item: dict, spec: dict) -> tuple[bool, bool]:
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
    want_sub3 = base_claude.startswith("opusplan") and d == 3 and "deep-reasoning" in rows and w >= 2
    return want_sub1, want_sub3


def cell(out, ana, row, d, r3, analysis):
    col = (str(d), "3" if r3 else "le2")
    key = (row,) + col
    if analysis and key in ana:
        return ana[key]
    return out[key]


def remove(c: dict, order: list, gone: str) -> list:
    """The order after one arm leaves: CF1 re-run on the two left (stored per cell), then the last arm alone."""
    if len(order) == 3:
        return [tuple(x) for x in c["without"][gone]]
    left = [a for a, _ in order if a != gone]
    return [(a, "") for a in left]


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
             "Kimi K3.1 Pro": "max", "Qwen3.8 Max": "xhigh", "Grok 4.7": "xhigh"}  # D >= 2 rungs (Step 4-OC)
A1_OC_PREM = {
    "agentic-code": "GLM-5.3", "terminal-tool": "GLM-5.3",
    "workflow-automation": "GLM-5.3", "research-synthesis": "GLM-5.3",
    "deep-reasoning": "Kimi K3.1 Pro", "science": "Kimi K3.1 Pro",
    "long-context": "Kimi K3.1 Pro", "doc-data-understanding": "Kimi K3.1 Pro",
    "knowledge-work": "Qwen3.8 Max",
}
STEP1_OC_GATES = ("high-volume", "bulk-gate", "bulk gate", "latency row", "factual-recall")
DS_LINE = ("DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri); "
           "its Zen free twin opencode/deepseek-v4.1-flash-free (DeepSeek V4.1 Flash 1214 Free, "
           "same build Go serves; zero allowance, 200k / 32k) stands in while the offer lasts.")
DS_NOTE = "peak hours cost 2×"
EMBER_LINE = ("Muse Ember 1.1: its Zen free twin opencode/muse-ember-1.1-free "
              "(same model, zero allowance, 1M / 270k) stands in while the offer lasts.")
EMBER_NOTE = "opencode/muse-ember-1.1-free"
GM1_LINE = ("Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on; "
            "limit USD 15 (Go console, 3 Dec 2026); if it errors or is overloaded, run the row's other model.")
GM1_NOTE = "opencode-go/gemini-4-argon"


def oc_expected(spec: dict, dec: dict, data: dict, policy: dict, item: dict | None = None) -> str | None:
    """Rule VR1 + PO1 + GM1 + A1-OC (iteration-61): derive expected_opencode wherever unambiguous.
    Gates, blocked evals and Step 1 OpenCode bulk/factual-recall gates return None (skipped)."""
    if spec.get("gate"):
        return None
    d = spec.get("d", 0)
    if d <= 1:
        tr = ((item or {}).get("tests_rule") or "").lower()
        if any(w in tr for w in STEP1_OC_GATES):
            return None
        p, _ = OCR.vr1_pair(data, policy, "other", "left", "confidential")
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
    out, ag_res, ana = bundle
    gate = spec.get("gate")
    if gate == "tg1":                                  # the only decline: the work needs Claude-only means
        return {"order": [("Claude", "")], "ag": ("use", "use Claude"), "first_stage": "gate"}
    if gate in ("offensive", "bio", "computer-use"):   # iteration-48: pick + not recommended, never `use ...`
        return {"order": [("Claude", "")], "ag": ag_pick(ag_res, spec), "np": GATE_NP[gate], "first_stage": "gate"}
    if gate == "latency":
        return {"order": [("OpenCode", ""), ("Claude", "")], "ag": ag_pick(ag_res, spec), "np": GATE_NP[gate],
                "first_stage": "latency"}
    d = spec["d"]
    rows = spec.get("rows") or ["other"]
    if d <= 1:
        ag = ag_res[("other", "le1")]
        order = [("OpenCode", "="), ("Antigravity", ""), ("Claude", "")]
        gone = spec.get("drop", [])
        if gone:
            left = [a for a, _ in order if a not in gone]
            order = [(a, "=" if i == 0 and len(left) >= 2 else "") for i, a in enumerate(left)]
        return {"order": order, "ag": ("model", (dag.SHORT[ag["model"]], ag["rung"])), "np": spec.get("np"), "first_stage": "d<=1", "rows": ["other"]}
    cells = [(row, cell(out, ana, row, d, spec.get("r3", False), spec.get("analysis", False)))
             for row in rows]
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
    for gone in spec.get("drop", []):
        order = remove(c, order, gone)
    sf = spec.get("shortfall")
    if sf == "OpenCode" and order[0][0] == "OpenCode" and d >= 2 and row in LISTED:
        order = [("Claude", "")] + [x for x in order if x[0] != "Claude"]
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
             "computer-use": "no verified evidence for computer-use on this arm",
             "latency": "no verified first-token evidence for latency-bound work",
             "ctx": "context over 512k exceeds Neon's 512k in-harness cap",
             "unconfirmed": "no verified evidence that Antigravity data use is switched off"}
GATE_NP = {g: g for g in ("offensive", "bio", "computer-use", "latency")}
TG1_AG = "use Claude — the work needs Claude-only means (TG1)."


def evidence(spec: dict, dec: dict) -> str | None:
    """The one-sentence Evidence for a derived cell. Hand-written for gates, mechanism and shortfall cases (spec['evidence'])."""
    if spec.get("evidence"):
        return spec["evidence"]
    if spec.get("gate"):
        return None
    arm, mark = dec["order"][0]
    pre = "".join("%s's limit is reached, so it leaves the comparison; " % g for g in spec.get("drop", []))
    if dec["first_stage"] == "d<=1":
        if pre:
            if len(dec["order"]) >= 2:
                return pre + "D≤1 has no capability row, so the rest tie and the fixed order OpenCode, Antigravity, Claude gives %s." % arm
            return pre + "D≤1 has no capability row, so %s is the only arm left." % arm
        return "D≤1: no capability row decides, so the three lines tie and the fixed order OpenCode, Antigravity, Claude puts OpenCode first."
    an = " and ".join(B.SHORT_ANCHOR[a] for a in B.anchors_of(dec["row"]))
    who = "OpenCode `#1`" if arm == "OpenCode" else "the Claude line" if arm == "Claude" else "Gemini 4 %s %s" % dec["ag"][1]
    if mark == "=":
        if dec.get("unrated"):
            return pre + "No anchor is published for two lines at the rungs they run (%s), so the cell is a tie: the fixed order OpenCode, Antigravity, Claude gives %s." % (an, arm)
        if dec.get("why") == "single" and dec.get("leader"):
            ldr = dec["leader"]
            single_a = next(a for a, d_ in dec["dirs"].items() if d_ == ldr)
            ldr_who = dec["labels"].get(ldr, ldr)
            skipped = [t for t in dec.get("trailed", []) if B.ORDER.index(t) < B.ORDER.index(arm)]
            tr = ("; %s trails by more than 1.5x" % ", ".join(skipped)) if skipped else ""
            return pre + "Tie on %s (%s leads %s alone%s): the fixed order OpenCode, Antigravity, Claude gives %s." % (
                an, ldr_who, B.SHORT_ANCHOR[single_a], tr, arm)
        if dec.get("why") == "split":
            parts = ["%s %s" % (B.SHORT_ANCHOR[a], d_) for a, d_ in dec["dirs"].items() if d_ is not None]
            skipped = [t for t in dec.get("trailed", []) if B.ORDER.index(t) < B.ORDER.index(arm)]
            tr = ("; %s trails by more than 1.5x" % ", ".join(skipped)) if skipped else ""
            return pre + "Tie on %s (anchors disagree: %s%s): the fixed order OpenCode, Antigravity, Claude gives %s." % (
                an, " vs ".join(parts), tr, arm)
        return pre + "Tie within 1.05 on %s: the fixed order OpenCode, Antigravity, Claude gives %s (%s)." % (an, arm, who)
    if mark == "†":
        return pre + "%s leads on %s (%s), but on one anchor or with the anchors disagreeing: low-confidence." % (arm, an, who)
    return pre + "%s leads on %s (%s), on agreeing anchors." % (arm, an, who)


def rewrite_golden(item: dict, spec: dict, dec: dict, want_sub1: bool = False, want_sub3: bool = False,
                   oc_changed: bool = False) -> str:
    lines = [ln for ln in item["golden_output"].strip().splitlines() if not ln.startswith("Subagents:")]
    heads = ("Claude:", "Antigravity:", "OpenCode:", "Evidence:")
    idx = {h: next(i for i, ln in enumerate(lines) if ln.startswith(h)) for h in heads}
    for h in heads[:3]:
        lines[idx[h]] = lines[idx[h]].replace(BADGE, "")
    if oc_changed:
        lines[idx["OpenCode:"]] = "OpenCode: " + item["expected_opencode"]
        has_ds = any(ln.startswith("DeepSeek V4.1 Flash:") for ln in lines)
        if "DeepSeek V4.1 Flash" in item["expected_opencode"] and not has_ds:
            lines.insert(idx["Evidence:"] + 1, DS_LINE)
        elif "DeepSeek V4.1 Flash" not in item["expected_opencode"] and has_ds:
            lines = [ln for ln in lines if not ln.startswith("DeepSeek V4.1 Flash:")]
        has_gm = any(ln.startswith("Gemini 4 Argon:") for ln in lines)
        if "Gemini 4 Argon" in item["expected_opencode"] and not has_gm:
            # insert after DeepSeek/Ember line (if present) else after Evidence:
            ins = next((i + 1 for i, ln in enumerate(lines) if ln.startswith("DeepSeek V4.1 Flash:")),
                       next(i + 1 for i, ln in enumerate(lines) if ln.startswith("Evidence:")))
            lines.insert(ins, GM1_LINE)
        elif "Gemini 4 Argon" not in item["expected_opencode"] and has_gm:
            lines = [ln for ln in lines if not ln.startswith("Gemini 4 Argon:")]
        idx = {h: next(i for i, ln in enumerate(lines) if ln.startswith(h)) for h in heads}
    # Step 7 rule 16: sync Muse Ember 1.1 Zen free-twin auto line on every matching golden
    has_em = any(ln.startswith("Muse Ember 1.1:") for ln in lines)
    if "Muse Ember 1.1" in item["expected_opencode"]:
        if not has_em:
            ins = next((i + 1 for i, ln in enumerate(lines) if ln.startswith("DeepSeek V4.1 Flash:")),
                       next(i + 1 for i, ln in enumerate(lines) if ln.startswith("Evidence:")))
            lines.insert(ins, EMBER_LINE)
    elif has_em:
        lines = [ln for ln in lines if not ln.startswith("Muse Ember 1.1:")]
    idx = {h: next(i for i, ln in enumerate(lines) if ln.startswith(h)) for h in heads}
    lines[idx["Claude:"]] = lines[idx["Claude:"]].split(" · subagents:")[0] + (SUB1_SUF if want_sub1 else "")
    kind, val = dec["ag"]
    if kind == "model":
        lines[idx["Antigravity:"]] = (
            "Antigravity: Gemini 4 %s · effort: %s" % val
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
    if spec.get("gate") or (spec.get("mech") and arm == "Claude"):
        low = tie = False
    if spec.get("expected_tie") is not None:
        tie = spec["expected_tie"]
    if spec.get("expected_low") is not None:
        low = spec["expected_low"]
    return {"expected_recommended": arm.lower(), "expected_low_confidence": low, "expected_tie": tie,
            "expected_antigravity": ("Gemini 4 %s · effort: %s" % val + (SUB3_SUF if want_sub3 else "") + (NP if dec.get("np") else "")) if kind == "model" else val}


def build() -> tuple[dict, list[str]]:
    data, policy = B.load()
    out, ag_res, data, policy = B.derive(data, policy)
    base, ana_all, m1 = B.variants(data, policy, ag_res)
    bundle = (out, ag_res, ana_all)
    doc = json.loads(EVALS.read_text(encoding="utf-8"))
    problems = []
    for item in doc["evals"]:
        spec = item.get("cf1")
        if item.get("blocked") or spec is None:
            continue
        dec = decide(spec, bundle)
        want_sub1, want_sub3 = derive_suffixes(item, spec)
        base_claude = item["expected_claude"].split(" · subagents:")[0]
        item["expected_claude"] = base_claude + (SUB1_SUF if want_sub1 else "")
        notes = list(item.get("expected_notes") or [])
        if want_sub1:
            if "model: haiku" not in notes:
                notes.append("model: haiku")
            item["expected_notes"] = notes
        elif "model: haiku" in notes:
            notes.remove("model: haiku")
            item["expected_notes"] = notes
        exp = expectations(spec, dec, want_sub3=want_sub3)
        oc = oc_expected(spec, dec, data, policy, item)
        oc_changed = bool(oc) and oc != item["expected_opencode"]      # only a pair that moved touches the golden
        if oc_changed:
            item["expected_opencode"] = oc
            notes = list(item.get("expected_notes") or [])
            if "DeepSeek V4.1 Flash" in oc and DS_NOTE not in notes:
                notes.insert(0, DS_NOTE)
            elif "DeepSeek V4.1 Flash" not in oc and DS_NOTE in notes:
                notes.remove(DS_NOTE)
            if "Gemini 4 Argon" in oc and GM1_NOTE not in notes:
                notes.append(GM1_NOTE)
            elif "Gemini 4 Argon" not in oc and GM1_NOTE in notes:
                notes.remove(GM1_NOTE)
            item["expected_notes"] = notes
        notes = list(item.get("expected_notes") or [])
        if "Muse Ember 1.1" in item["expected_opencode"] and EMBER_NOTE not in notes:
            notes.append(EMBER_NOTE)
            item["expected_notes"] = notes
        elif "Muse Ember 1.1" not in item["expected_opencode"] and EMBER_NOTE in notes:
            notes.remove(EMBER_NOTE)
            item["expected_notes"] = notes
        for k, v in exp.items():
            item[k] = v
        item["golden_output"] = rewrite_golden(item, spec, dec, want_sub1=want_sub1, want_sub3=want_sub3, oc_changed=oc_changed)
        item.pop("ag_opt", None)
    return doc, problems


def check_pairs() -> int:
    data, policy = B.load()
    out, ag_res, data, policy = B.derive(data, policy)
    _, ana_all, _ = B.variants(data, policy, ag_res)
    bundle = (out, ag_res, ana_all)
    doc = json.loads(EVALS.read_text(encoding="utf-8"))
    checked = skipped = 0
    bad = []
    for item in doc["evals"]:
        spec = item.get("cf1")
        if item.get("blocked") or spec is None:
            skipped += 1
            continue
        dec = decide(spec, bundle)
        want = oc_expected(spec, dec, data, policy, item)
        if want is None:
            skipped += 1
            continue
        checked += 1
        got = item.get("expected_opencode")
        if got != want:
            bad.append((item["id"], got, want))
    if bad:
        for eid, got, want in bad:
            print(f"ERROR [eval-pairs] {eid}: expected_opencode {got!r} != derived {want!r}")
        print(f"eval pairs FAILED: {len(bad)} mismatch(es) across {checked} checked ({skipped} skipped)")
        return 1
    print(f"eval pairs OK: {checked} evals match VR1/PO1/GM1/A1-OC ({skipped} skipped: gates/blocked)")
    return 0


def main() -> int:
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
