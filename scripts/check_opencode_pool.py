#!/usr/bin/env python3
"""Prove that skill/SKILL.md's OpenCode arm matches the machine-readable policy.

    MIRROR   evals/policy/routing_policy.json   the 19-model pool, Step 4-OC rows, badge table
    RUNTIME  skill/SKILL.md                      the only file the router reads

Checks (all mechanical, all fail loudly):

  1. The roster table names exactly the 19 pool models, with the same Go cap, tier
     (B budget / P premium / G Gemini / N non-confidential / D dominated) and
     tasks-per-month. (Columns: # | Model | II | TB | USD/task | II v5 | cap | tasks/mo | tier | Notes.)
  2. Every Step 4-OC row (R<=2 pair, R=3 pair, NC1 variants) equals the mirror,
     and no row ever emits a model whose status is `dominated`.
  3. The badge table (side and dagger per cell: D=2 / D=3 at R<=2, D=2 / D=3 at R=3) equals the mirror, and no
     Step 4-OC row ever emits a premium model (Rule BUD1).
  4. Every OpenCode line in a worked example names only routable pool models, an
     effort that OpenCode actually offers for that model (policy `opencode_variants`), never `GLM-5.3 · low` / `Kimi K3 · low`, and never a
     USD 15-cap model at `low` (only the latency row's GPT 6 Luna is exempt).
  5. No model outside the 19 appears in a Step 4-OC row or an example.
  6. Rule GM1: Gemini 4 Argon is an overlay the confidential default eliminates -- it appears in no Step 4-OC
     table cell, the rule text names every policy `gm1_rows` row and says only Rule NC1 returns it to the pool
     (55-day retention, Go privacy table 19 Nov 2026); an example that names it carries the auto-added Gemini line (Step 7 rule 11).

    python scripts/check_opencode_pool.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import derive_opencode_rows as dr  # noqa: E402

# iteration-33: a premium model (tier P is by name, Rule BUD1) whose Go limit rose above premium-class cap
# pressure. Listed, not silently allowed: the tier review is a routing-rule change for its own iteration.
PREMIUM_ABOVE_BOUND = {
    "GLM-5.3": "Go limit USD 200 (Go page and catalogue agree, 1 Dec 2026; USD 100 on 17 Nov, 15 before) -- budget-class cap "
               "pressure, tier kept by name pending a BUD1 review (iteration-41: the user decides)",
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
    roster = table_after(skill, "**OpenCode pool — the 21 rated models**")
    roster_caps = {}
    for r in roster:
        if len(r) < 10 or not r[0].isdigit():
            continue
        roster_caps[strip_md(r[1])] = int(re.sub(r"\D", "", strip_md(r[6])) or 0)
        name_ = strip_md(r[1])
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

    # 1b -- tasks/month recomputed from the Arena snapshot; tier membership is BY NAME (Rule
    # BUD1), with a sanity bound that the named premium models stay at or below 35 tasks/month.
    evidence = json.loads((ROOT / "skill" / "opencode-evidence.json").read_text(encoding="utf-8"))
    arena = evidence["anchors"]["Arena Agent Arena (net outcome vs avg model, %)"]["cost_per_task_p50_usd"]
    alias = {"Muse Spark 1.3 Contributor": "Muse Spark 1.3"}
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

    # 1c -- Rule BUD1 states membership by name: the rule block must name every tier-P and
    # tier-B model and must not fall back on the retired numeric thresholds (140 / 35).
    bud1 = re.search(r"<!-- rule:BUD1 -->\n(.*?)\n<!-- /rule:BUD1 -->", skill, re.S)
    if not bud1:
        errors.append("BUD1: rule block missing from SKILL.md")
    else:
        for m, meta in pool.items():
            if meta["tier"] in ("P", "B") and not mentions(m, bud1.group(1)):
                errors.append("BUD1: the rule text does not name %s (tier %s)" % (m, meta["tier"]))
        for stale in ("140 or more", "at most 35"):
            if stale in bud1.group(1):
                errors.append("BUD1: the rule text still carries the numeric threshold %r" % stale)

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
        if len(r) < 4:
            continue
        cap_cell, r2, r3, evid = r[0], r[1], r[2], r[3]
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
        for t in key_tags:
            seen.add(t)
            w = want.get(t)
            if not w:
                errors.append("Step 4-OC row %r has no entry in the policy" % t)
                continue
            if a != w["r_le_2"]:
                errors.append("row %r R<=2: SKILL.md %s, policy %s" % (t, a, w["r_le_2"]))
            if b != w["r_eq_3"]:
                errors.append("row %r R=3: SKILL.md %s, policy %s" % (t, b, w["r_eq_3"]))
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

    # Rule GM1 -- Gemini 4 Argon is an overlay: it is in NO Step 4-OC table cell, the GM1 rule
    # names every policy gm1 row, and the rule says it is open to confidential work.
    gm1 = list(policy.get("gm1_rows", []))
    for r in rows:
        if len(r) >= 3 and (mentions("Gemini 4 Argon", r[1]) or mentions("Gemini 4 Argon", r[2])):
            errors.append("GM1: Gemini 4 Argon sits in a Step 4-OC pair (row %r); it is an overlay, not a table entry" % r[0][:40])
    gm1_text = re.search(r"<!-- rule:GM1 -->\n(.*?)\n<!-- /rule:GM1 -->", skill, re.S)
    if not gm1_text:
        errors.append("GM1: rule block missing from SKILL.md")
    else:
        for t in gm1:
            if "`%s`" % t not in gm1_text.group(1):
                errors.append("GM1: the rule text does not name policy row %r" % t)
        if "only Rule NC1 returns it to the pool" not in gm1_text.group(1):
            errors.append("GM1: the rule text must say the confidential default eliminates Gemini 4 Argon and "
                          "only Rule NC1 returns it to the pool (Go privacy table 19 Nov 2026: 55-day retention)")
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
                    errors.append("Step 4-OC emits premium model %s in row %r (Rule BUD1)" % (m, r[0][:40]))

    # 2b -- every Step 4-OC pair must sit near the top of the independent-evidence consensus
    free_alias = {"MiniMax M3.1 Flash Free": "MiniMax M3.1 Flash"}
    for tag in dr.TAGS:
        w = want.get(tag)
        if not w:
            continue
        rank = [r[0] for r in dr.consensus(evidence, tag, dr.ROUTABLE)]   # routable models, best first
        for col in ("r_le_2", "r_eq_3"):
            for m in w[col]:
                m = free_alias.get(m, m)
                if m not in rank:
                    errors.append("consensus: %s has no independent evidence for %r but row %r emits it" % (m, tag, tag))
                elif rank.index(m) > 3:
                    errors.append("consensus: %s is #%d of %d for %r (top-4 required) but row %r emits it"
                                  % (m, rank.index(m) + 1, len(rank), tag, tag))

    # 2c -- iteration-33: Rule PO1's order is derived (derive_opencode_rows.po1_order), not hand-set:
    # the leader stays first at D <= 2 only on a BD1 direction, otherwise the more cap-efficient model leads.
    errors.extend(dr.selftest())
    for tag in list(dr.TAGS) + ["terminal-tool"]:
        w = want.get(tag)
        if not w:
            continue
        for col, key in (("left", "r_le_2"), ("right", "r_eq_3")):
            order, why = dr.po1_order(evidence, policy, tag, w[key], col)
            if order != w[key]:
                errors.append("PO1: %s %s column is %s, derived %s (%s)" % (tag, col, w[key], order, why))

    # 2d -- iteration-40: the `#2` slot is derived head-to-head (derive_opencode_rows.second_slot): candidates
    # are compared only on anchors that rate both, BD1 gives a direction, otherwise the cap-efficient one wins.
    # A row with fewer than two candidates besides its leader is not evaluable and keeps its pair.
    for tag in dr.TAGS:
        w = want.get(tag)
        if not w:
            continue
        leader, second, why = dr.second_slot(evidence, policy, tag)
        if second is None:
            continue
        for col in ("r_le_2", "r_eq_3"):
            if set(w[col]) != {leader, second}:
                errors.append("#2 slot: %s %s is %s, derived {%s, %s} (%s)" % (tag, col, w[col], leader, second, why))

    # 3 -- badge table ------------------------------------------------------------
    # iteration-31: four cell columns (R = 3 split by depth) and a dagger per cell, e.g. "opencode†".
    brow = table_after(skill, "| Dominant capability | `D = 2`, `R ≤ 2` | `D = 3`, `R ≤ 2` | `D = 2`, `R = 3` | `D = 3`, `R = 3` | Evidence to name |", True)
    wantb = policy["badge_table"]
    seenb = set()
    cols = ("d2_r_le_2", "d3_r_le_2", "d2_r3", "d3_r3")

    def side(cell):
        s = "opencode" if "OpenCode" in cell else "claude" if "Claude" in cell else None
        return s + "†" if s and "†" in cell else s

    for r in brow:
        if len(r) < 6:
            continue
        tags = [t for t in re.findall(r"`([a-z-]+)`", r[0]) if t in wantb]
        if "anything else" in r[0]:
            tags = ["other"]
        for t in tags:
            seenb.add(t)
            w = wantb[t]
            got = tuple(side(r[i]) for i in range(1, 5))
            want_ = tuple(w[c] for c in cols)
            if got != want_:
                errors.append("badge row %r: SKILL.md %s, policy %s" % (t, got, want_))
    for t in wantb:
        if t not in seenb:
            errors.append("policy badge row %r is missing from SKILL.md" % t)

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
                errors.append("example emits premium model %s without a stated OpenCode shortfall (Rule BUD1)" % model)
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
            if st in ("routable-nc1",) and model != "Grok 4.7" and "non-confidential" not in block \
                    and "nothing confidential" not in block and "Luna" in model:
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
