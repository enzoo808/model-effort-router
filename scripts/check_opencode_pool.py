#!/usr/bin/env python3
"""Prove that skill/SKILL.md's OpenCode arm matches the machine-readable policy.

    MIRROR   evals/policy/routing_policy.json   the 23-model pool, Step 4-OC rows, badge cells
    RUNTIME  skill/SKILL.md                      the only file the router reads

Checks (all mechanical, all fail loudly):

  1. The roster table names exactly the 23 pool models, with the same Go cap, tier
     (B routable / P above the share ceiling / G Gemini / N non-confidential / D dominated) and
     tasks-per-month. (Columns: # | Model | II | TB | USD/task | II v5 | cap | tasks/mo | tier | Notes.)
  2. Every Step 4-OC row (R<=2 pair, R=3 pair, NC1 variants) equals the mirror,
     and no row ever emits a model whose status is `dominated`.
  3. The mirror carries the derived badge cells (Rule CF1; the table itself is proven by check_antigravity.py), and no
     Step 4-OC row ever emits a premium model (tier P: above the share ceiling, Rule VR1).
  4. Every OpenCode line in a worked example names only routable pool models, an
     effort that OpenCode actually offers for that model (policy `opencode_variants`), never `GLM-5.3 · low` / `Kimi K3 · low`, and never a
     USD 15-cap model at `low` (only the latency row's GPT 6 Luna is exempt).
  5. No model outside the 24 appears in a Step 4-OC row or an example.
  6. Rule GM1: Gemini 4 Argon is an overlay (open by default, not gated on NC1) -- it appears only as `#1` of the
     right column on its six `gm1_rows`, followed by the row's former `#1`; the rule text names every policy
     `gm1_rows` row and says it never takes a slot at `D ≤ 2` with `R ≤ 2`;
     an example that names it carries the auto-added Gemini line (Step 7 rule 11).
  7. Rule VR1 (iteration-44): every Step 4-OC pair equals the pair
     `derive_opencode_rows.vr1_pair` derives at the shipped parameters (share ceiling 2%, share_eff floor
     0.40, F = 50 left / 70 right, k = 1.5), and every emitted model has at least one independent value
     on the row's anchors.

    python scripts/check_opencode_pool.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import derive_opencode_rows as dr  # noqa: E402

# iteration-44 (Rule VR1): the pool tier is set by data -- a model is routable (tier B) when its
# share of the shared monthly allowance (100 / tasks_mo) is at or below 2%; tier P (above the
# ceiling or n/p share) is escalation-only through A1-OC. GLM-5.3 (share 0.65%) moved to tier B.
PREMIUM_ABOVE_BOUND: dict[str, str] = {
    "Kimi K3.1 Pro": "28 Dec 2026 Arena p50 USD 1.32 on a USD 60 cap = 45 tasks, share 2.2%, above the 2% ceiling",
    "Kimi K3.2 Flash": "28 Dec 2026 Arena p50 USD 0.31 on a USD 15 cap = 48 tasks, share 2.08%, above the 2% ceiling",
}

ROOT = Path(__file__).resolve().parent.parent
POLICY = ROOT / "evals" / "policy" / "routing_policy.json"
SKILL = ROOT / "skill" / "SKILL.md"


def cells(row: str) -> list[str]:
    return [c.strip() for c in row.strip().strip("|").split("|")]


def table_after(skill: str, heading: str, heading_is_header: bool = False) -> list[list[str]]:
    """Data rows of the first markdown table after `heading` (the header row is dropped).
    If `heading` is itself the table's header line, pass heading_is_header=True."""
    i = skill.find(heading)
    if i < 0:
        return []
    rows, started = [], False
    for ln in (skill[i:].split("\n") if heading_is_header else skill[i:].split("\n")[1:]):
        s = ln.strip()
        if s.startswith("|"):
            started = True
            if set(s.replace("|", "").strip()) <= set("-: "):
                continue
            rows.append(cells(s))
        elif started:
            break
    return rows if heading_is_header else rows[1:]


def models_in(text: str, names: list[str]) -> list[str]:
    pat = "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
    return re.findall(pat, text)


def mentions(model: str, text: str) -> bool:
    """Whole-name match: `MiniMax M3` must not fire inside `MiniMax M3.1 Flash Free`, nor `GLM-5.3`
    inside `GLM-5.3-Flash`."""
    return re.search(re.escape(model) + r"(?![-\w]|\.\d)", text) is not None


def strip_md(s: str) -> str:
    return re.sub(r"[*`]", "", s).strip()


def main() -> int:
    policy = json.loads(POLICY.read_text(encoding="utf-8"))
    skill = SKILL.read_text(encoding="utf-8")
    pool = policy["pool"]["models"]
    outside = policy["pool"]["outside_main_pool"]
    names = list(pool)
    errors: list[str] = []

    # 1 -- roster -----------------------------------------------------------------
    rated = sum(1 for meta in pool.values() if meta["tier"] != "—")
    roster = table_after(skill, f"**OpenCode pool — the {len(names)} models ({rated} rated)**")
    roster_caps = {}
    roster_rows = {}
    for r in roster:
        if len(r) < 10 or not r[0].isdigit():
            continue
        roster_caps[strip_md(r[1])] = int(re.sub(r"\D", "", strip_md(r[6])) or 0)
        name_ = strip_md(r[1])
        roster_rows[name_] = " | ".join(r)
        if name_ in pool:
            tier_ = strip_md(r[8])
            if tier_ != pool[name_]["tier"]:
                errors.append("roster tier for %s is %r, policy says %r" % (name_, tier_, pool[name_]["tier"]))
            tpm_txt = strip_md(r[7])
            tpm_ = int(tpm_txt) if tpm_txt.isdigit() else None
            if tpm_ != pool[name_]["tasks_per_month"]:
                errors.append("roster tasks/mo for %s is %r, policy says %r"
                              % (name_, tpm_, pool[name_]["tasks_per_month"]))
    if set(roster_caps) != set(names):
        errors.append("roster table names %s; policy pool is %s" %
                      (sorted(set(roster_caps) ^ set(names)), len(names)))
    for m, cap in roster_caps.items():
        if m in pool and pool[m]["cap_usd"] != cap:
            errors.append("roster cap for %s is USD %d, policy says USD %d" % (m, cap, pool[m]["cap_usd"]))
    if len(roster_caps) != len(names):
        errors.append("roster must hold exactly %d models, found %d" % (len(names), len(roster_caps)))

    # 1b -- tasks/month recomputed from the Arena snapshot; tier membership is BY DATA (Rule
    # VR1: share = 100/tasks_mo at or below 2%), with a sanity bound that the tier-P models
    # (above the ceiling) stay at or below 35 tasks/month.
    evidence = json.loads((ROOT / "skill" / "opencode-evidence.json").read_text(encoding="utf-8"))
    arena = evidence["anchors"]["Arena Agent Arena (net outcome vs avg model, %)"]["cost_per_task_p50_usd"]
    alias = {}
    for m, meta in pool.items():
        key = alias.get(m, m)
        if key in arena and meta["tasks_per_month"] is not None and meta["cap_usd"]:
            calc = round(meta["cap_usd"] / arena[key])
            if calc != meta["tasks_per_month"]:
                errors.append("tasks/month for %s: policy %s, cap / Arena p50 = %s" % (m, meta["tasks_per_month"], calc))
        if meta["tier"] == "P" and meta["tasks_per_month"] is not None and meta["tasks_per_month"] > 35:
            if m in PREMIUM_ABOVE_BOUND:
                print("NOTE [opencode-pool] premium model %s buys %s tasks/month, above the <= 35 bound: %s"
                      % (m, meta["tasks_per_month"], PREMIUM_ABOVE_BOUND[m]))
            else:
                errors.append("premium model %s buys %s tasks/month (sanity bound is <= 35)" % (m, meta["tasks_per_month"]))

    # 1b2 -- revision mismatch informational notice + SKILL.md pool-row label check
    for m, rev in evidence.get("pool_revisions", {}).items():
        if m not in pool:
            continue
        served = rev.get("served_revision")
        measured = rev.get("measured_revision")
        if served and measured and served != measured:
            print("INFO [opencode-pool] %s: served_revision=%s != measured_revision=%s (since %s)"
                  % (m, served, measured, rev.get("served_since", "?")))
            row_txt = roster_rows.get(m, "")
            if "figures here" not in row_txt and "1017" not in row_txt:
                errors.append("pool row for %s has served_revision %s != measured_revision %s "
                              "but lacks 'figures here' or '1017'" % (m, served, measured))

    # 1c -- Rule VR1 states membership by data: the rule block must name every tier-P and
    # tier-B model and must not fall back on the retired numeric thresholds (140 / 35).
    bud1 = re.search(r"<!-- rule:VR1 -->\n(.*?)\n<!-- /rule:VR1 -->", skill, re.S)
    if not bud1:
        errors.append("VR1: rule block missing from SKILL.md")
    else:
        for m, meta in pool.items():
            if meta["tier"] in ("P", "B") and not mentions(m, bud1.group(1)):
                errors.append("VR1: the rule text does not name %s (tier %s)" % (m, meta["tier"]))
        for stale in ("140 or more", "at most 35"):
            if stale in bud1.group(1):
                errors.append("VR1: the rule text still carries the numeric threshold %r" % stale)

    # 2 -- Step 4-OC rows ---------------------------------------------------------
    rows = table_after(skill, "| Dominant capability | `R ≤ 2` → `#1` · `#2` |", True)
    if not rows:
        errors.append("could not find the Step 4-OC table in SKILL.md")
    want = policy["step4_oc_rows"]
    seen = set()

    def rows_naming(model):
        """Step 4-OC rows whose `#1`/`#2` cells name `model` as a whole name."""
        return [r for r in rows if len(r) >= 3 and (mentions(model, r[1]) or mentions(model, r[2]))]
    for r in rows:
        if len(r) < 5:
            continue
        cap_cell, r2, r3, fr_cell, evid = r[0], r[1], r[2], r[3], r[4]
        tags = re.findall(r"`([a-z-]+)`", cap_cell)
        key_tags = [t for t in tags if t in want or t in
                    ("agentic-code", "terminal-tool", "deep-reasoning", "knowledge-work",
                     "workflow-automation", "long-context", "research-synthesis",
                     "doc-data-understanding", "science", "latency-volume")]
        if "D ≤ 1" in cap_cell and not key_tags:
            key_tags = ["D<=1"]
        if "anything else" in cap_cell:
            key_tags = ["other"]
        if not key_tags:
            continue  # orchestration / anything else are checked below
        a = models_in(r2, names)
        b = models_in(r3, names) if strip_md(r3) != "same" else a
        fr_models = models_in(fr_cell, list(dr.FREE_DISPLAY.values()))
        for t in key_tags:
            seen.add(t)
            w = want.get(t)
            if not w:
                errors.append("Step 4-OC row %r has no entry in the policy" % t)
                continue
            if a != w["r_le_2"]:
                errors.append("row %r R<=2: SKILL.md %s, policy %s" % (t, a, w["r_le_2"]))
            # GM1 rows print the final pair directly: Argon #1, then the VR1 right column's former #1.
            # The policy keeps the underlying VR1 pair (checked against derive_opencode_rows below).
            want_b = ["Gemini 4 Argon", w["r_eq_3"][0]] if t in policy.get("gm1_rows", []) else w["r_eq_3"]
            if b != want_b:
                errors.append("row %r R=3: SKILL.md %s, policy %s" % (t, b, want_b))
            if "free_r_le_2" not in w or "free_r_eq_3" not in w:
                errors.append("row %r policy missing free_r_le_2 / free_r_eq_3 (Rule FR2)" % t)
            else:
                want_fr = [dr.FREE_DISPLAY[w["free_r_le_2"]]] if w["free_r_le_2"] == w["free_r_eq_3"] else [
                    dr.FREE_DISPLAY[w["free_r_le_2"]], dr.FREE_DISPLAY[w["free_r_eq_3"]]]
                if fr_models != want_fr:
                    errors.append("row %r Free (FR2): SKILL.md %s, policy %s" % (t, fr_models, want_fr))
        if key_tags[0] in policy.get("gm1_rows", []):
            if "GM1 right" in evid:
                errors.append("row %r: a `GM1 right` entry remains in the evidence cell; "
                              "the right column prints Argon and the former `#1` directly" % key_tags[0])
        if "NC1" in evid:
            nc_tag = key_tags[0]
            nc_key = nc_tag + "+NC1"
            if nc_key in want:
                got = models_in(evid[evid.find("NC1"):], names)[:2]
                variant = want[nc_key]["r_le_2"]
                it = iter(variant)
                if not got or not all(g in it for g in got):  # got must be a subsequence of the variant
                    errors.append("row %r NC1 variant: SKILL.md %s, policy %s" % (nc_tag, got, variant))
    for t in want:
        if "+NC1" in t:
            continue
        if t not in seen:
            errors.append("policy row %r is missing from the Step 4-OC table" % t)

    # Rule GM1 -- Gemini 4 Argon is an overlay printed directly: `#1` of the right column on its six
    # rows only, nowhere else in the table; the GM1 rule names every policy gm1 row.
    gm1 = list(policy.get("gm1_rows", []))
    for r in rows:
        if len(r) < 3:
            continue
        is_gm1_row = any(t in gm1 for t in re.findall(r"`([a-z-]+)`", r[0]))
        if mentions("Gemini 4 Argon", r[1]):
            errors.append("GM1: Gemini 4 Argon sits in the left column (row %r); it is a right-column overlay only" % r[0][:40])
        if mentions("Gemini 4 Argon", r[2]) and not is_gm1_row:
            errors.append("GM1: Gemini 4 Argon sits in the right column of non-GM1 row %r" % r[0][:40])
        if is_gm1_row and not mentions("Gemini 4 Argon", r[2]):
            errors.append("GM1: Gemini 4 Argon missing from the right column of GM1 row %r" % r[0][:40])
    gm1_text = re.search(r"<!-- rule:GM1 -->\n(.*?)\n<!-- /rule:GM1 -->", skill, re.S)
    if not gm1_text:
        errors.append("GM1: rule block missing from SKILL.md")
    else:
        for t in gm1:
            if "`%s`" % t not in gm1_text.group(1):
                errors.append("GM1: the rule text does not name policy row %r" % t)
        if "never takes a slot at `D ≤ 2` with `R ≤ 2`" not in gm1_text.group(1):
            errors.append("GM1: the rule text must say Gemini 4 Argon never takes a slot at `D ≤ 2` with `R ≤ 2`")
        if "only Rule NC1 returns it to the pool" in gm1_text.group(1):
            errors.append("GM1: the rule text must no longer gate Gemini 4 Argon on Rule NC1")
        if "Contributor" in gm1_text.group(1) and "gemini-4-argon-contributor" in gm1_text.group(1):
            errors.append("GM1: the rule text still names the retired Contributor route id")

    # no emitted row may name a dominated or outside model
    for m, meta in pool.items():
        if meta["status"] in ("dominated", "unrated"):
            for r in rows_naming(m):
                errors.append("Step 4-OC emits %s model %s in row %r" % (meta["status"], m, r[0][:40]))
    for o in outside:
        for r in rows_naming(o):
            errors.append("Step 4-OC emits %s, which is outside the 19-model pool" % o)
    for m, meta in pool.items():
        if meta["status"] == "premium":
            for r in rows:
                if len(r) >= 3 and re.search(re.escape(m) + r"(?!-)", r[1] + " " + r[2]):
                    errors.append("Step 4-OC emits premium model %s in row %r (Rule VR1)" % (m, r[0][:40]))

    # Rule FR2 -- free-lane fifth line: rule block present and every derived free pick matches.
    fr2_text = re.search(r"<!-- rule:FR2 -->\n(.*?)\n<!-- /rule:FR2 -->", skill, re.S)
    if not fr2_text:
        errors.append("FR2: rule block missing from SKILL.md")
    else:
        for req in ("deepseek-v4.1-flash-free", "muse-ember-1.1-free", "200k", "none usable", "use Claude"):
            if req not in fr2_text.group(1):
                errors.append("FR2: the rule text must mention %r" % req)

    # 2b -- iteration-44/67: Rule VR1 derives every pair and Rule FR2 derives every free pick.
    errors.extend(dr.selftest())
    for tag in dr.TAGS:
        w = want.get(tag)
        if not w:
            continue
        for col, key, fkey in (("left", "r_le_2", "free_r_le_2"), ("right", "r_eq_3", "free_r_eq_3")):
            order, why = dr.vr1_pair(evidence, policy, tag, col)
            if order != w[key]:
                errors.append("VR1: %s %s column is %s, derived %s (%s)" % (tag, col, w[key], order, why))
            fp, fwhy = dr.fr2_pick(evidence, policy, tag, col)
            if w.get(fkey) != fp:
                errors.append("FR2: %s %s free pick is %r, derived %r (%s)" % (tag, col, w.get(fkey), fp, fwhy))
        for m in w["r_le_2"] + w["r_eq_3"]:
            if not any(dr.get_val(evidence, a, m) is not None for a in dr.TAGS[tag]):
                errors.append("VR1: %s has no independent evidence for %r but row %r emits it" % (m, tag, tag))
    for special, src_row in (("D<=1", "other"), ("latency-volume", "latency-volume")):
        w = want.get(special)
        if w:
            fp, fwhy = dr.fr2_pick(evidence, policy, src_row, "left")
            for fkey in ("free_r_le_2", "free_r_eq_3"):
                if w.get(fkey) != fp:
                    errors.append("FR2: %s %s is %r, derived %r (%s)" % (special, fkey, w.get(fkey), fp, fwhy))

    # 3 -- the badge table is checked by scripts/check_antigravity.py (iteration-47: Rule CF1 derives it
    # from the three arms' evidence); here only the policy mirror must still carry the derived cells.
    seenb = set(policy.get("badge_cells", {}).get("rows", {}))
    if not seenb:
        errors.append("the policy mirror carries no badge_cells (Rule CF1)")

    # 4/5 -- worked examples ---------------------------------------------------------
    lines = skill.split("\n")
    fences = [i for i, ln in enumerate(lines) if ln.strip() == "```"]
    n_ex = 0
    for a, b in zip(fences[0::2], fences[1::2]):
        block = "\n".join(lines[a + 1:b])
        oc = next((ln.strip()[len("OpenCode:"):].strip() for ln in block.split("\n")
                   if ln.strip().startswith("OpenCode:")), None)
        if oc is None or "<" in oc:
            continue
        n_ex += 1
        oc_fr = next((ln.strip()[len("OpenCode Free:"):].strip() for ln in block.split("\n")
                      if ln.strip().startswith("OpenCode Free:")), None)
        if oc_fr is None:
            errors.append("example is missing an OpenCode Free: line (FR2): %r" % oc[:60])
        else:
            fr_body = oc_fr.replace("✅ RECOMMENDED AI · ", "").strip()
            if fr_body.lower().startswith(("use claude", "none usable")):
                if "Free lane:" in block:
                    errors.append("example prints 'Free lane:' auto line when OpenCode Free has no model: %r" % oc_fr)
            else:
                fr_used = models_in(fr_body, list(dr.FREE_DISPLAY.values()))
                if len(fr_used) != 1:
                    errors.append("example OpenCode Free line must name one proven free twin: %r" % oc_fr)
                em_fr = re.search(r"effort:\s*(\w+)", fr_body)
                if not em_fr or em_fr.group(1) not in ("low", "max"):
                    errors.append("example OpenCode Free effort must be low or max: %r" % oc_fr)
                if "Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line." not in block:
                    errors.append("example names a free twin without the Rule 17 Free lane auto line: %r" % oc_fr)
        if oc.lower().startswith(("use claude", "unverified")):
            continue
        if "Gemini 4 Argon" in oc and "Gemini 4 Argon: opencode-go/gemini-4-argon —" not in block:
            errors.append("example names Gemini 4 Argon without the auto-added Gemini line (Step 7 rule 11)")
        parts = re.split(r"#\s*[12]\b", oc)[1:]
        for p in parts:
            used = models_in(p, names + outside)
            if not used:
                errors.append("example OpenCode pick names no pool model: %r" % p[:60])
                continue
            model = used[0]
            if model in outside:
                errors.append("example names %s, outside the 19-model pool" % model)
                continue
            st = pool[model]["status"]
            if st in ("dominated", "unrated"):
                errors.append("example emits %s model %s" % (st, model))
            if st == "premium" and "fell short" not in block:
                errors.append("example emits premium model %s without a stated OpenCode shortfall (Rule VR1)" % model)
            em = re.search(r"effort:\s*(\w+)", p)
            eff = em.group(1) if em else None
            allowed = policy["effort"]["opencode_variants"].get(model)
            if allowed is None:
                errors.append("no OpenCode variant list in the policy for %s" % model)
            elif eff not in allowed:
                errors.append("effort %r for %s is not an OpenCode variant of that model %s" % (eff, model, allowed))
            if eff == "low" and model in ("GLM-5.3", "Kimi K3"):
                errors.append("%s · low is dominated (Rule E6) and must never be emitted" % model)
            if eff == "low" and pool[model]["cap_usd"] == 15 and model != "GPT 6 Luna":
                errors.append("USD 15-cap model %s at low violates Rule CAP1 (D<=1 goes to the Flash tier)" % model)
            if st in ("routable-nc1",) and "non-confidential" not in block \
                    and "nothing confidential" not in block:
                errors.append("%s emitted without a stated non-confidentiality (Rule NC1)" % model)

    if n_ex == 0:
        errors.append("no OpenCode example lines found in SKILL.md — the parser or the file broke")

    for e in errors:
        print("ERROR [opencode-pool] %s" % e)
    if errors:
        print("\n%d error(s). The shipped OpenCode arm must match the policy mirror." % len(errors))
        return 1
    print("opencode pool OK: %d pool models, %d Step 4-OC rows, %d badge rows, %d example lines match the policy"
          % (len(roster_caps), len(seen), len(seenb), n_ex))
    return 0


if __name__ == "__main__":
    sys.exit(main())
