#!/usr/bin/env python3
"""Derive the OpenCode pair per capability by Rule VR1 (value-ratio selection).

    python scripts/derive_opencode_rows.py            # print the VR1 tables
    python scripts/derive_opencode_rows.py --json     # machine-readable
    python scripts/derive_opencode_rows.py --selftest # VR1 unit cases

Input: skill/opencode-evidence.json (independent anchors only) and
evals/policy/routing_policy.json (tasks_per_month: a model's weight on Go's one
shared monthly allowance).

Rule VR1 (iteration-44; replaces the by-name budget tier of BUD1 and the
PO1/second_slot ordering that used to sit here):

  1. Candidates are the rated Go models that pass the Step 1 gates (the case:
     default, NC1 or image) and whose share of the monthly
     allowance, share = 100 / tasks_mo, is at or below the ceiling S = 2%.
     A model above the ceiling, or with no tasks_mo, is never #1 or #2 -- it
     keeps its A1-OC escalation role (Gemini 4 Argon keeps Rule GM1).
  2. share_eff = max(share, 0.40): the user runs about 100 agent tasks a
     month, so any model buying 250+ tasks a month is not allowance-bound.
  3. perf(m, row) = mean over the row's anchors that rate m of its score
     divided by the best candidate's score on that anchor (Elo rows GDPval-AA
     and AA-Briefcase: 2 / (1 + 10 ** ((best - m) / 400)); lower-better rows:
     best / score). Arena Agent and the Omniscience INDEX (v1 and v1.1) are
     not ratio scales and never feed perf; Omniscience accuracy and
     hallucination rate do. Versions never mix: on research-synthesis a model
     with a v1.1 row is rated on the v1.1 anchors only, one without on v1.
  4. E = perf / share_eff. A candidate is eligible only at >= F% of the best
     candidate's perf -- F = 50 in the left column (D <= 2 and R <= 2), 70 in
     the right (D = 3 or R = 3) -- and may take #1 only if rated on at least
     min(N_row, 2) of the row's anchors (N_row = anchors that at least two
     candidates rate); it may still take #2.
  5. Sort the eligible by E. If E1 / E2 < k (k = 1.5) the top two are tied:
     the right column takes the higher perf, the left the lower share_eff;
     otherwise the higher E wins. #2 = the same test among the rest.

`scripts/check_opencode_pool.py` fails unless every Step 4-OC cell equals the
pair this script derives at the same parameters.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "skill" / "opencode-evidence.json"
POLICY = ROOT / "evals" / "policy" / "routing_policy.json"

# ---------------------------------------------------------------- model universe
CANDIDATES = [
    "MiMo-V2.6-Pro", "GLM-5.3", "Kimi K3", "Grok 4.7", "Muse Spark 1.3 Contributor",
    "GLM-5.3-Flash", "MiMo-V2.6-Flash", "DeepSeek V4.1 Flash", "GPT 6 Luna",
    "Qwen3.8 Max", "Gemini 4 Argon", "Qwen4 Max", "Hy4", "GLM-5.4", "MiniMax M4",
    "Muse Ember 1.1", "Step 5", "Hy4 flash",
]
EVIDENCE_ALIAS = {"Muse Spark 1.3 Contributor": "Muse Spark 1.3"}
# Step 1 gates per case: default removes models that train on prompts (Muse Spark 1.3 Contributor);
# image also removes GLM-5.3; long-context removes Grok 4.7.
CONF_REMOVE = {"Muse Spark 1.3 Contributor"}
CASES = {
    "confidential": [m for m in CANDIDATES if m not in CONF_REMOVE],
    "nc1": list(CANDIDATES),
    "image": [m for m in CANDIDATES if m not in CONF_REMOVE and m != "GLM-5.3"],
}
# D1 (iteration-65): factual-recall gate removes any candidate whose AA-Omniscience v1.1
# hallucination rate at the emitted rung (or nearest published rung if unpublished) is > 60%.
OMNI_V11_HALL = "AA-Omniscience v1.1 hallucination rate (lower better)"
HALLUCINATION_THRESHOLD = 60.0

# Rule FR2 (iteration-67): the two proven Zen free twins (documented as not trained on).
FREE_TWINS = ["DeepSeek V4.1 Flash", "Muse Ember 1.1"]
FREE_DISPLAY = {
    "DeepSeek V4.1 Flash": "DeepSeek V4.1 Flash 1214 Free",
    "Muse Ember 1.1": "Muse Ember 1.1 Free",
}
FREE_PREFER = "Muse Ember 1.1"   # wider limits (1M / 270k vs 200k / 32k) breaks VR1 ties

# which anchors feed which capability (aggregates / partial versions excluded).
# terminal-tool reads its own Step 2 anchors only: AA Terminal-Bench 4.0 and the
# Vals table, two measurements of the same 4.0 version -- not FrontierCode-AA 2.0
# or DeepSWE (iteration-44).
TAGS = {
    "agentic-code": ["AA Terminal-Bench 4.0", "DeepSWE v1.1 (Mercor/Datacurve)",
                     "Arena Agent Arena (net outcome vs avg model, %)",
                     "Terminal-Bench 4.0 (Vals)", "FrontierSWE v2",
                     "AA FrontierCode-AA 2.0"],
    "terminal-tool": ["AA Terminal-Bench 4.0", "Terminal-Bench 4.0 (Vals)"],
    "deep-reasoning": ["AA-HLE-Diamond", "AA-CritPt v2 (Hard)", "ARC-AGI-2"],
    "knowledge-work": ["GDPval-AA (Elo)", "AA-Briefcase", "AA-AnalystAgent", "AA Harvey LAB (legal)"],
    "workflow-automation": ["AA AutomationBench", "AA Tau3 Banking", "AA ITBench", "AA EnterpriseOps-Gym",
                            "tau2-bench"],
    "long-context": ["AA-LCR", "MLCR-AA"],
    "research-synthesis": ["AA-Omniscience Index", "AA-Omniscience hallucination rate (lower better)",
                           "AA-Omniscience v1.1 index", "AA-Omniscience v1.1 accuracy",
                           "AA-Omniscience v1.1 hallucination rate (lower better)"],
    "science": ["AA-HLE-Diamond", "AA-CritPt v2 (Hard)", "AA-Terminal-Bench-Science 0.1"],
    "doc-data-understanding": ["GDP.pdf", "AA-MMMU-Pro (multimodal)"],
    "other": ["AA Intelligence Index v5.0.2"],
}

# ---------------------------------------------------------------- VR1 parameters
CEILING = 2.0      # S: share % at or below which a model may take a slot
S0 = 0.40          # share_eff floor: 100 tasks/mo x 2.5 = 250+ tasks is not allowance-bound
FLOOR = {"left": 50.0, "right": 70.0}   # F% of the best candidate's perf
K = 1.5            # tie band
NONRATIO = {"Arena Agent Arena (net outcome vs avg model, %)",
            "AA-Omniscience Index", "AA-Omniscience v1.1 index"}
ELO_ANCHORS = {"GDPval-AA (Elo)", "AA-Briefcase"}
V1_ANCHORS = {"AA-Omniscience Index", "AA-Omniscience hallucination rate (lower better)"}
V11_ANCHORS = {"AA-Omniscience v1.1 index", "AA-Omniscience v1.1 accuracy",
               "AA-Omniscience v1.1 hallucination rate (lower better)"}


def tasks_per_month(policy: dict, m: str) -> float | None:
    return policy["pool"]["models"][m]["tasks_per_month"]


def share_of(policy: dict, m: str) -> float | None:
    """share = 100 / tasks_mo (percent of the shared monthly allowance per real agent task)."""
    tpm = tasks_per_month(policy, m)
    return 100.0 / tpm if tpm else None


def is_factual_recall_gated(data: dict | None, m: str) -> bool:
    """D1: gate any candidate whose AA-Omniscience v1.1 hallucination rate is > 60%."""
    if not data:
        return False
    v = get_val(data, OMNI_V11_HALL, m)
    return v is not None and v > HALLUCINATION_THRESHOLD


def candidates_for(case: str, row: str, policy: dict, data: dict | None = None) -> list[str]:
    if data is None:
        data = json.loads(DATA.read_text(encoding="utf-8"))
    pool = policy["pool"]["models"]
    cands = [m for m in CASES[case] if m in pool
             and share_of(policy, m) is not None and share_of(policy, m) <= CEILING + 1e-9]
    if row == "research-synthesis":
        cands = [m for m in cands if not is_factual_recall_gated(data, m)]
    if row == "long-context":
        cands = [m for m in cands if m != "Grok 4.7"]   # context > 500k gate
    return cands


def get_val(data: dict, anchor: str, m: str) -> float | None:
    anc = data["anchors"].get(anchor)
    if anc is None:
        return None
    v = anc["values"].get(m)
    if v is None:
        v = anc["values"].get(EVIDENCE_ALIAS.get(m, m))
    return float(v) if isinstance(v, (int, float)) else None


def compute(data: dict, policy: dict, case: str, row: str):
    """(perf, share_eff, rated, N_row) for every candidate; perf in [0, 1]."""
    cands = candidates_for(case, row, policy, data)
    sh = {m: max(share_of(policy, m), S0) for m in cands}
    # versions never mix on research-synthesis: a model with a v1.1 row drops the
    # frozen v1 anchors, one without drops the v1.1 anchors.
    v11 = ({m for m in cands if get_val(data, "AA-Omniscience v1.1 index", m) is not None}
           if row == "research-synthesis" else set())
    vals_by_a: dict[str, dict[str, float]] = {}
    for a in TAGS[row]:
        vals = {}
        for m in cands:
            if row == "research-synthesis":
                if m in v11 and a in V1_ANCHORS:
                    continue
                if m not in v11 and a in V11_ANCHORS:
                    continue
            v = get_val(data, a, m)
            if v is not None:
                vals[m] = v
        vals_by_a[a] = vals
    well = [a for a in TAGS[row] if len(vals_by_a[a]) >= 2]
    n_row = len(well)
    rated = {m: sum(1 for a in well if m in vals_by_a[a]) for m in cands}
    perf: dict[str, float] = {}
    used: dict[str, list[str]] = {}
    for a in TAGS[row]:
        vals = vals_by_a[a]
        if not vals or a in NONRATIO:
            continue
        hb = data["anchors"][a]["higher_better"]
        if a in ELO_ANCHORS:
            best = max(vals.values())
            norm = lambda v, b=best: 2.0 / (1.0 + 10.0 ** ((b - v) / 400.0))   # noqa: E731
        elif hb:
            best = max(vals.values())
            norm = lambda v, b=best: v / b                                      # noqa: E731
        else:
            best = min(vals.values())
            norm = lambda v, b=best: b / v                                      # noqa: E731
        for m, v in vals.items():
            used.setdefault(m, []).append(a.split(" (")[0])
            perf[m] = perf.get(m, 0.0) + norm(v)
    perf = {m: s / len(used[m]) for m, s in perf.items()}
    return perf, sh, rated, n_row, used


def vr1_pair(data: dict, policy: dict, row: str, column: str, case: str = "confidential"):
    """Rule VR1: (#1, #2, why) for a Step 4-OC cell. column 'left' = D <= 2 and R <= 2."""
    perf, sh, rated, n_row, used = compute(data, policy, case, row)
    if not perf:
        return None, "thin: no rated candidate"
    bestp = max(perf.values())
    f = FLOOR[column] / 100.0
    elig = [m for m in perf if perf[m] >= f * bestp]
    e = {m: perf[m] / sh[m] for m in elig}
    order = sorted(elig, key=lambda m: -e[m])
    thr = min(n_row, 2)
    leaders = [m for m in order if rated[m] >= thr]

    def top(pool):
        if not pool:
            return None, "empty"
        if len(pool) == 1:
            return pool[0], "single eligible"
        a, b = pool[0], pool[1]
        r = e[a] / e[b] if e[b] > 0 else float("inf")
        if r < K:
            if column == "right":
                w = max([a, b], key=lambda m: perf[m])
                why = f"tie E-ratio {r:.2f} < {K} -> higher perf"
            else:
                w = min([a, b], key=lambda m: sh[m])
                why = f"tie E-ratio {r:.2f} < {K} -> lower share_eff"
        else:
            w = a
            why = f"clear E-ratio {r:.2f} >= {K} -> higher E"
        return w, why

    p1, why1 = top(leaders if leaders else order)
    rest = [m for m in order if m != p1]
    p2, why2 = top(rest)
    cov = f"coverage >= {thr} of {n_row}"
    detail = (f"perf {p1} {100 * perf[p1]:.1f}% E {e[p1]:.2f} ({', '.join(used[p1])}); "
              f"#2 {p2} perf {100 * perf[p2]:.1f}% E {e[p2]:.2f}" if p2 else "no #2")
    return [p1, p2], f"{why1}; {why2}; {cov}; {detail}"


def fr2_pick(data: dict, policy: dict, row: str, column: str = "left",
             case: str = "confidential", ctx_over_200k: bool = False):
    """Rule FR2 (iteration-67): free-lane pick from the two proven Zen twins
    (DeepSeek V4.1 Flash 1214 Free, Muse Ember 1.1 Free) using VR1's perf, floor,
    coverage and tie band K = 1.5 with share ignored; ties go to wider limits
    (Muse Ember 1.1, 1M/270k vs 200k/32k). Returns (paid_model_name | None, why)."""
    if row == "latency-volume":
        if ctx_over_200k:
            return None, "context > 200k removes DeepSeek Free; Ember TTFT 22.5s fails latency-volume"
        return "DeepSeek V4.1 Flash", "latency-volume: DeepSeek 1214 230 tok/s (Ember TTFT 22.5s)"
    perf, _sh, rated, n_row, used = compute(data, policy, case, row)
    cands = [m for m in FREE_TWINS if m in perf]
    if ctx_over_200k:
        cands = [m for m in cands if m != "DeepSeek V4.1 Flash"]
    if not cands:
        return None, "no usable free twin"
    if len(cands) == 1:
        m = cands[0]
        return m, f"sole usable twin; perf {m} {100 * perf[m]:.1f}% ({', '.join(used[m])})"
    bestp = max(perf.values())
    f = FLOOR[column] / 100.0
    elig = [m for m in cands if perf[m] >= f * bestp] or cands
    thr = min(n_row, 2)
    leaders = [m for m in elig if rated[m] >= thr]
    pool = leaders if leaders else elig
    if len(pool) == 1:
        m = pool[0]
        why = f"floor/coverage >= {thr} of {n_row}"
        return m, f"{why}; perf {m} {100 * perf[m]:.1f}% ({', '.join(used[m])})"
    a, b = sorted(pool, key=lambda m: -perf[m])
    r = perf[a] / perf[b] if perf[b] > 0 else float("inf")
    if r < K:
        w = FREE_PREFER if FREE_PREFER in (a, b) else a
        why = f"tie perf-ratio {r:.2f} < {K} -> wider limits ({w})"
    else:
        w = a
        why = f"clear perf-ratio {r:.2f} >= {K} -> higher perf ({w})"
    detail = (f"perf {a} {100 * perf[a]:.1f}% ({', '.join(used[a])}) vs "
              f"{b} {100 * perf[b]:.1f}% ({', '.join(used[b])})")
    return w, f"{why}; {detail}"


def selftest() -> list[str]:
    """VR1 unit cases on synthetic data; returns the failures (empty = pass)."""
    def mk(vals, hb=True):
        return {"values": vals, "higher_better": hb}
    # shares all at or below the 2% ceiling (tasks >= 50) except D (25%).
    pol = {"pool": {"models": {m: {"tasks_per_month": t} for m, t in
                               [("A", 50), ("B", 62), ("C", 50), ("D", 4), ("E", 1000)]}}}
    TAGS["_selftest"] = ["A1", "A2"]
    CASES["_selftestcase"] = ["A", "B", "C", "D", "E", "X", "Y"]
    fails = []
    try:
        # unit 1 (v3): A perf 80 / share 2.0, B perf 60 / share 1.61 -> E 0.40 vs 0.37, a tie at k.
        data = {"anchors": {"A1": mk({"A": 80.0, "B": 60.0}), "A2": mk({"A": 80.0, "B": 60.0})}}
        pair, _ = vr1_pair(data, pol, "_selftest", "left", case="_selftestcase")
        if pair != ["B", "A"]:
            fails.append(f"unit1 left: {pair}, want [B, A] (tie -> lower share_eff)")
        pair, _ = vr1_pair(data, pol, "_selftest", "right", case="_selftestcase")
        if pair != ["A", "B"]:
            fails.append(f"unit1 right: {pair}, want [A, B] (tie -> higher perf)")
        # unit 2: X perf 0.75 / share 1.0, Y perf 1.0 / share 2.0 (the ceiling) -> E-ratio
        # exactly 1.5, which is NOT a tie: X wins on E although Y has the higher perf.
        data = {"anchors": {"A1": mk({"X": 75.0, "Y": 100.0}), "A2": mk({"X": 75.0, "Y": 100.0})}}
        pol2 = {"pool": {"models": {"X": {"tasks_per_month": 100}, "Y": {"tasks_per_month": 50}}}}
        for col in ("left", "right"):
            pair, why = vr1_pair(data, pol2, "_selftest", col, case="_selftestcase")
            if pair != ["X", "Y"]:
                fails.append(f"unit2 {col}: {pair}, want [X, Y] (E-ratio 1.50 is not a tie; {why})")
        # unit 3: a model above the 2% ceiling never takes a slot, whatever its perf.
        data = {"anchors": {"A1": mk({"A": 80.0, "D": 99.0}), "A2": mk({"A": 80.0, "D": 99.0})}}
        pair, _ = vr1_pair(data, pol, "_selftest", "left", case="_selftestcase")
        if "D" in (pair or []):
            fails.append(f"unit3: {pair} names the above-ceiling model D")
        # unit 4: a one-anchor model cannot lead a two-anchor row but may take #2.
        data = {"anchors": {"A1": mk({"A": 80.0, "B": 60.0, "C": 99.0}), "A2": mk({"A": 80.0, "B": 60.0})}}
        pair, _ = vr1_pair(data, pol, "_selftest", "left", case="_selftestcase")
        if pair and pair[0] == "C":
            fails.append(f"unit4: {pair} lets the one-anchor model C lead")
        # unit 5: the floor keeps a weak candidate out of the right column.
        data = {"anchors": {"A1": mk({"A": 90.0, "E": 30.0}), "A2": mk({"A": 90.0, "E": 30.0})}}
        pair, _ = vr1_pair(data, pol, "_selftest", "right", case="_selftestcase")
        if "E" in (pair or []):
            fails.append(f"unit5: {pair} admits E below the F=70 floor")
        # unit 6 (D1): factual-recall threshold > 60% on AA-Omniscience v1.1 hallucination
        data = {"anchors": {
            "AA-Omniscience v1.1 index": mk({"A": 10.0, "B": 15.0, "C": 20.0}),
            "AA-Omniscience v1.1 accuracy": mk({"A": 30.0, "B": 40.0, "C": 50.0}),
            OMNI_V11_HALL: mk({"A": 59.9, "B": 60.2, "C": 40.0}, hb=False),
        }}
        pair, _ = vr1_pair(data, pol, "research-synthesis", "left", case="_selftestcase")
        if "B" in (pair or []) or set(pair or []) != {"A", "C"}:
            fails.append(f"unit6: {pair}, want B (60.2% > 60%) gated and A (59.9%) kept")
        # unit 7 (FR2): free-lane selection on the two proven twins
        pol_fr = {"pool": {"models": {
            "DeepSeek V4.1 Flash": {"tasks_per_month": 667},
            "Muse Ember 1.1": {"tasks_per_month": 2000},
        }}}
        CASES["_selftestfr"] = list(FREE_TWINS)
        # 7a: perf gap < K (1.5) -> wider limits (Muse Ember 1.1)
        data_fr = {"anchors": {
            "A1": mk({"DeepSeek V4.1 Flash": 90.0, "Muse Ember 1.1": 80.0}),
            "A2": mk({"DeepSeek V4.1 Flash": 90.0, "Muse Ember 1.1": 80.0}),
        }}
        w, _ = fr2_pick(data_fr, pol_fr, "_selftest", "left", case="_selftestfr")
        if w != "Muse Ember 1.1":
            fails.append(f"unit7a: {w}, want Muse Ember 1.1 (gap 1.125 < 1.5 -> wider limits)")
        # 7b: perf gap >= K (1.5) -> higher perf (DeepSeek V4.1 Flash)
        data_fr2 = {"anchors": {
            "A1": mk({"DeepSeek V4.1 Flash": 90.0, "Muse Ember 1.1": 50.0}),
            "A2": mk({"DeepSeek V4.1 Flash": 90.0, "Muse Ember 1.1": 50.0}),
        }}
        w, _ = fr2_pick(data_fr2, pol_fr, "_selftest", "left", case="_selftestfr")
        if w != "DeepSeek V4.1 Flash":
            fails.append(f"unit7b: {w}, want DeepSeek V4.1 Flash (gap 1.80 >= 1.5 -> higher perf)")
        # 7c: context > 200k removes DeepSeek Free even when DeepSeek leads on perf
        w, _ = fr2_pick(data_fr2, pol_fr, "_selftest", "left", case="_selftestfr", ctx_over_200k=True)
        if w != "Muse Ember 1.1":
            fails.append(f"unit7c: {w}, want Muse Ember 1.1 (ctx > 200k removes DeepSeek Free)")
        # 7d: coverage >= min(N_row, 2) keeps 2-anchor DeepSeek ahead of 1-anchor Ember
        data_fr3 = {"anchors": {
            "A1": mk({"DeepSeek V4.1 Flash": 80.0, "Muse Ember 1.1": 95.0}),
            "A2": mk({"DeepSeek V4.1 Flash": 80.0}),
        }}
        # Add a third candidate so A2 has >=2 candidates (n_row = 2)
        pol_fr3 = {"pool": {"models": {
            "DeepSeek V4.1 Flash": {"tasks_per_month": 667},
            "Muse Ember 1.1": {"tasks_per_month": 2000},
            "C": {"tasks_per_month": 100},
        }}}
        CASES["_selftestfr3"] = list(FREE_TWINS) + ["C"]
        data_fr3["anchors"]["A2"]["values"]["C"] = 70.0
        w, _ = fr2_pick(data_fr3, pol_fr3, "_selftest", "left", case="_selftestfr3")
        if w != "DeepSeek V4.1 Flash":
            fails.append(f"unit7d: {w}, want DeepSeek V4.1 Flash (2/2 coverage vs 1/2)")
        # 7e: factual-recall gate (>60% hall) removes DeepSeek Free
        data_fr4 = {"anchors": {
            "AA-Omniscience v1.1 index": mk({"DeepSeek V4.1 Flash": -0.5, "Muse Ember 1.1": 6.8}),
            "AA-Omniscience v1.1 accuracy": mk({"DeepSeek V4.1 Flash": 38.8, "Muse Ember 1.1": 25.0}),
            OMNI_V11_HALL: mk({"DeepSeek V4.1 Flash": 64.2, "Muse Ember 1.1": 24.2}, hb=False),
        }}
        w, _ = fr2_pick(data_fr4, pol_fr, "research-synthesis", "left", case="_selftestfr")
        if w != "Muse Ember 1.1":
            fails.append(f"unit7e: {w}, want Muse Ember 1.1 (64.2% hall removes DeepSeek Free)")
        # 7f: latency-volume + ctx > 200k -> None (none usable)
        w, _ = fr2_pick(data_fr, pol_fr, "latency-volume", "left", case="_selftestfr", ctx_over_200k=True)
        if w is not None:
            fails.append(f"unit7f: {w}, want None (latency-volume + ctx > 200k eliminates both)")
    finally:
        TAGS.pop("_selftest", None)
        CASES.pop("_selftestcase", None)
        CASES.pop("_selftestfr", None)
        CASES.pop("_selftestfr3", None)
    return fails


def main() -> int:
    if "--selftest" in sys.argv:
        fails = selftest()
        print("\n".join(fails) if fails else "VR1 selftest: all cases pass")
        return 1 if fails else 0
    data = json.loads(DATA.read_text(encoding="utf-8"))
    policy = json.loads(POLICY.read_text(encoding="utf-8"))
    as_json = "--json" in sys.argv
    case = "nc1" if "--nc1" in sys.argv else "image" if "--image" in sys.argv else "confidential"
    result = {}
    for row in TAGS:
        entry = {}
        for col in ("left", "right"):
            pair, why = vr1_pair(data, policy, row, col, case)
            fp, fwhy = fr2_pick(data, policy, row, col, case)
            entry[col] = {"pair": pair, "why": why, "free": fp, "free_display": FREE_DISPLAY.get(fp), "free_why": fwhy}
        result[row] = entry
        if not as_json:
            print(f"\n== {row}  ({case})")
            for col in ("left", "right"):
                p = result[row][col]["pair"]
                fdisp = result[row][col]["free_display"] or "none usable"
                print(f"  {col:5s} {' · '.join(p) if p else 'thin'}  |  free: {fdisp}")
                print(f"        {result[row][col]['why']}")
                print(f"        free: {result[row][col]['free_why']}")
    # D<=1 and latency-volume free picks
    d1_fp, d1_fwhy = fr2_pick(data, policy, "other", "left", case)
    lat_fp, lat_fwhy = fr2_pick(data, policy, "latency-volume", "left", case)
    result["D<=1"] = {"left": {"free": d1_fp, "free_display": FREE_DISPLAY.get(d1_fp), "free_why": d1_fwhy},
                      "right": {"free": d1_fp, "free_display": FREE_DISPLAY.get(d1_fp), "free_why": d1_fwhy}}
    result["latency-volume"] = {"left": {"free": lat_fp, "free_display": FREE_DISPLAY.get(lat_fp), "free_why": lat_fwhy},
                                "right": {"free": lat_fp, "free_display": FREE_DISPLAY.get(lat_fp), "free_why": lat_fwhy}}
    if not as_json:
        print(f"\n== D<=1 ({case})\n  free: {FREE_DISPLAY.get(d1_fp)} ({d1_fwhy})")
        print(f"\n== latency-volume ({case})\n  free: {FREE_DISPLAY.get(lat_fp)} ({lat_fwhy})")
    if as_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
