#!/usr/bin/env python3
"""Prove that the Antigravity arm and the badge table in skill/SKILL.md are what the data derives.

    DATA     skill/opencode-evidence.json  (`antigravity` + `claude` + `anchors`: AA v5.1 image, read 22 Dec 2026)
    DERIVE   scripts/derive_antigravity_rows.py (Rule AG2), scripts/derive_badges.py (Rule CF1)
    MIRROR   evals/policy/routing_policy.json  (`antigravity`, `badge_cells`)
    RUNTIME  skill/SKILL.md                    the only file the router reads
    AUDIT    skill/opencode-benchmarks.md      section 31 (the derived block holds every figure)

Checks (all mechanical):

  1. The Step 4-AG table in SKILL.md and the mirror's `rows` equal what the derive script computes from the
     evidence, cell by cell, and so does the one-line `D <= 1` pick.
  2. `AG-OPT` is ONE constant line in SKILL.md, `AG-OPT: confirmed` (the shipped value, iteration-47), and the
     mirror says the same. The user sets it back to `unconfirmed` to close the arm to confidential work.
  3. Every rung the arm can write is a rung the picker lists for that model (Carbon has no `xhigh`), every anchor
     value the derivation reads exists, and the arm never writes a Claude model.
  4. Rule AG1 names every gate the mirror lists; every worked example prints all four lines in order and every
     `Antigravity:` line is a Gemini 4 model at a listed rung (optionally ` - not recommended: ...`), or TG1's `use Claude - ...`.
  5. SKILL.md is at most 79,000 bytes (the ceiling is not raised; room is made by moving text into
     opencode-benchmarks.md).
  6. Rule CF1: the badge table in SKILL.md, the mirror's `badge_cells` and the derived block of
     opencode-benchmarks.md section 31 equal what derive_badges.py computes; its selftest and its structural
     assertions (D=3 column, analysis variant, Rule M1, dropping an arm) pass; SM1 and AG3 are gone.
     Rule BR1: the browser row, its mirror and the Rule 18 line on browser goldens match browser_cells().

    python scripts/check_antigravity.py [--root PATH]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import derive_antigravity_rows as dag  # noqa: E402
import derive_badges as dbg  # noqa: E402

CEILING = 79000
GATE_WORDS = ["offensive security", "biology-adjacent", "computer-use", "TG1", "`latency-volume`", "512k"]


NP_MARK = " — not recommended"
ORCH_PLANNERS = ("Neon", "Carbon", "Hydrogen", "Helium", "Claude Opus 5.6")
ORCH_EXECUTORS = ("Helium", "Hydrogen", "Neon", "Claude Sonnet 5.6")
MODEL_LINE = re.compile(
    r"((?:Gemini 4 (?:Neon|Carbon|Hydrogen)|Gemini Helium)) · effort: (\w+)"
    r"(?: · Orchestrator: planner (Neon|Carbon|Hydrogen|Helium|Claude Opus 5\.6) (\w+), executor (Helium|Hydrogen|Neon|Claude Sonnet 5\.6) (\w+))?"
    r"(?:" + NP_MARK + r": (.+))?$"
)


BROWSER_LINE = "Antigravity browser:"


def ag_line_errors(raw: str, ag: dict) -> list[str]:
    """Rule AG1 (iteration-48): only TG1 prints `use ...` (as `use Claude — <reason, <= 20 words>`); every other
    Antigravity line names a Gemini 4 model at a picker rung; Rule SUB3 (iteration-69) appends the fixed
    ` · Orchestrator: planner Neon high, executor Helium high` exactly on Carbon/Neon lines with no
    ` — not recommended` (never Hydrogen, TG1 or NP lines); ` — not recommended: <reason, <= 12 words>`
    where a gate fires; a line marked not recommended carries no badge."""
    body = raw.replace("✅ RECOMMENDED AI · ", "")
    if body.startswith("use "):
        if not re.match(r"use Claude — \S", body) or len(body.split(" — ", 1)[1].split()) > 20 or "TG1" not in body:
            return ["only TG1 may print `use ...`, as `use Claude — <reason naming TG1, <= 20 words>`: %r" % body]
        return []
    mm = MODEL_LINE.match(body)
    if not mm or mm.group(2) not in ag["models"][mm.group(1)]["picker_rungs"]:
        return ["Antigravity line is not a Gemini 4 model at a picker rung (only TG1 may print `use ...`): %r" % body]
    errs = []
    want_orch = mm.group(1) in ("Gemini 4 Carbon", "Gemini 4 Neon") and mm.group(7) is None
    if want_orch and mm.group(3) is None:
        errs.append("Carbon/Neon line without ` — not recommended` must carry the SUB3 Orchestrator suffix: %r" % body)
    if mm.group(3) is not None:
        if not want_orch:
            errs.append("Orchestrator suffix only on Carbon/Neon lines with no ` — not recommended` (SUB3): %r" % body)
        if (mm.group(3), mm.group(4), mm.group(5), mm.group(6)) != ("Neon", "high", "Helium", "high"):
            errs.append("Orchestrator suffix must be exactly `planner Neon high, executor Helium high` (SUB3): %r" % body)
        for role, model_short, rung in (("planner", mm.group(3), mm.group(4)), ("executor", mm.group(5), mm.group(6))):
            full = "Gemini Helium" if model_short == "Helium" else "Gemini 4 " + model_short
            allowed = ag["models"][full]["picker_rungs"] if full in ag["models"] else ("low", "medium", "high")
            if rung not in allowed:
                errs.append("Orchestrator %s %s rung %r not in %s" % (role, model_short, rung, allowed))
    if mm.group(7) is not None and len(mm.group(7).split()) > 12:
        errs.append("not-recommended reason is over 12 words: %r" % body)
    if mm.group(7) is not None and "RECOMMENDED AI" in raw:
        errs.append("a line marked not recommended cannot carry the badge: %r" % raw)
    return errs


def main() -> int:
    root = Path(sys.argv[sys.argv.index("--root") + 1]) if "--root" in sys.argv else HERE.parent
    skill_path = root / "skill" / "SKILL.md"
    skill = skill_path.read_text(encoding="utf-8")
    policy = json.loads((root / "evals" / "policy" / "routing_policy.json").read_text(encoding="utf-8"))
    evidence = json.loads((root / "skill" / "opencode-evidence.json").read_text(encoding="utf-8"))
    ag = evidence["antigravity"]
    mirror = policy["antigravity"]
    errors: list[str] = []

    errors.extend(dag.selftest())
    res = dag.derive(ag)

    # 1 -- table -------------------------------------------------------------------
    want_table = dag.render_table(res)
    i = skill.find(want_table[0])
    if i < 0:
        errors.append("the Step 4-AG table header is missing from SKILL.md")
    else:
        got = []
        for ln in skill[i:].split("\n"):
            if ln.startswith("|"):
                got.append(ln.rstrip())
            else:
                break
        if got != want_table:
            for a, b in zip(got, want_table):
                if a != b:
                    errors.append("Step 4-AG row differs: SKILL.md %r, derived %r" % (a, b))
            if len(got) != len(want_table):
                errors.append("Step 4-AG table has %d lines, derived %d" % (len(got), len(want_table)))
    le1 = "`D ≤ 1`, any tag: **%s** `low`." % dag.le1_text(res)
    if le1 not in skill:
        errors.append("the D ≤ 1 line should read %r" % le1)
    for (row, col), v in res.items():
        key = "D<=1" if col == "le1" else "D=" + col
        m = mirror["rows"].get(row, {}).get(key)
        want = {"model": dag.SHORT[v["model"]], "rung": v["rung"]}
        if m != want:
            errors.append("mirror row %s %s is %s, derived %s" % (row, key, m, want))

    # 2 -- AG-OPT --------------------------------------------------------------------
    consts = re.findall(r"^AG-OPT: (\S+)$", skill, re.M)
    if consts != ["confirmed"]:
        errors.append("SKILL.md must carry exactly one line `AG-OPT: confirmed`, found %s" % consts)
    if mirror.get("ag_opt") != "confirmed":
        errors.append("the mirror's ag_opt is %r, expected 'confirmed'" % mirror.get("ag_opt"))

    # 3 -- rungs and data ---------------------------------------------------------------
    for name, meta in ag["models"].items():
        mm = mirror["models"].get(name)
        if not mm or mm["rungs"] != meta["picker_rungs"] or mm["top_rung"] != meta["top_rung"]:
            errors.append("mirror model %s does not match the evidence picker rungs %s" % (name, meta["picker_rungs"]))
        if meta["top_rung"] not in meta["picker_rungs"] or "low" not in meta["picker_rungs"] or "high" not in meta["picker_rungs"]:
            errors.append("%s: low / high / top rung must all be picker rungs" % name)
    for (row, col), v in res.items():
        if v["rung"] not in ag["models"][v["model"]]["picker_rungs"]:
            errors.append("%s %s writes rung %s, which the picker does not list for %s" % (row, col, v["rung"], v["model"]))
    for row, anchors in dag.ROWS.items():
        for a in anchors:
            if a not in ag["anchors"]:
                errors.append("anchor %r of row %s is missing from the evidence" % (a, row))
    # iteration-70: require values only for the (anchor, model, rung) combos the
    # derivation reads — the AG picks at their rungs plus the D=3 perf candidates
    # (Helium MLCR/GDPval are n/p by design and read nowhere: AG+H keeps Hydrogen there).
    used = set()
    for (row, col), v in res.items():
        for a in dag.ROWS[row]:
            if a not in dag.NONRATIO:
                used.add((a, v["model"], v["rung"]))
    for row in dag.ROWS:
        if row == "knowledge-work":
            continue  # D=3 there is the fixed Helium pick, no perf comparison
        for a in dag.ROWS[row]:
            if a in dag.NONRATIO:
                continue
            for m in dag.D3_CANDS:
                used.add((a, m, ag["models"][m]["top_rung"]))
    for a, m, r in sorted(used):
        if dag.value(ag, a, m, r) is None:
            errors.append("no %s value for %s at %s (derivation reads it)" % (a, m, r))
    lf = mirror.get("line_forms") or {}
    if not all(k in lf for k in ("model", "not_recommended", "tg1_only")):
        errors.append("the mirror must carry antigravity.line_forms (model / not_recommended / tg1_only), Rule AG1")
    if mirror.get("claude_models_emitted") is not False:
        errors.append("the mirror must declare claude_models_emitted: false")
    tbl = "\n".join(want_table)
    if re.search(r"Opus|Sonnet|Haiku|Fable", tbl):
        errors.append("the Step 4-AG table names a Claude model")

    # 4 -- AG1 gates, examples -------------------------------------------------------------
    m = re.search(r"<!-- rule:AG1 -->\n(.*?)\n<!-- /rule:AG1 -->", skill, re.S)
    if not m:
        errors.append("AG1: rule block missing from SKILL.md")
    else:
        for w in GATE_WORDS:
            if w not in m.group(1):
                errors.append("AG1 does not name the gate %r" % w)
    lines = skill.split("\n")
    fences = [k for k, ln in enumerate(lines) if ln.strip() == "```"]
    n_ex = 0
    for a, b in zip(fences[0::2], fences[1::2]):
        block = lines[a + 1:b]
        if not block or not block[0].startswith("Claude:") or any("<" in ln for ln in block):
            continue
        n_ex += 1
        heads = [ln.split(":", 1)[0] for ln in block if re.match(r"(Claude|Antigravity|OpenCode Free|OpenCode|Evidence):", ln)]
        if heads[:5] != ["Claude", "Antigravity", "OpenCode", "OpenCode Free", "Evidence"]:
            errors.append("example does not print Claude / Antigravity / OpenCode / OpenCode Free / Evidence in order: %r" % block[0][:50])
        agl = next((ln for ln in block if ln.startswith("Antigravity:")), None)
        if agl is None:
            errors.append("example without an Antigravity: line: %r" % block[0][:50])
            continue
        for e in ag_line_errors(agl[len("Antigravity:"):].strip(), ag):
            errors.append(e)
    if n_ex == 0:
        errors.append("no worked examples found")

    # 5 -- AG1 grammar in the goldens and the Turkish mirror's examples (iteration-48) -----------------
    evals_doc = json.loads((root / "evals" / "routing" / "evals.json").read_text(encoding="utf-8"))["evals"]
    np_gates = {"offensive", "bio", "computer-use", "latency"}
    for it in evals_doc:
        if it.get("blocked"):
            continue
        spec, exp = it.get("cf1") or {}, it.get("expected_antigravity", "")
        gline = next((ln for ln in it["golden_output"].splitlines() if ln.startswith("Antigravity:")), "")
        for e in ag_line_errors(gline[len("Antigravity:"):].strip(), ag):
            errors.append("eval %s golden: %s" % (it["id"], e))
        if (spec.get("gate") == "browser") != (BROWSER_LINE in it["golden_output"]):
            errors.append("eval %s: the Rule 18 browser line belongs on browser cases only (BR1)" % it["id"])
        if spec.get("gate") == "tg1":
            want = exp == "use Claude"
        else:
            np_here = spec.get("gate") in np_gates or bool(spec.get("np"))
            want = exp.endswith(NP_MARK) == np_here and exp.startswith("Gemini ")
        if not want:
            errors.append("eval %s: expected_antigravity %r does not match its gates (suffix exactly where they fire; only TG1 `use Claude`)" % (it["id"], exp))
    tr = (root / "claude-ai" / "instructions.tr.md").read_text(encoding="utf-8").split("\n")
    tf = [k for k, ln in enumerate(tr) if ln.strip() == "```"]
    for a, b in zip(tf[0::2], tf[1::2]):
        blk = tr[a + 1:b]
        if blk and blk[0].startswith("Claude:") and not any("<" in ln for ln in blk):
            theads = [ln.split(":", 1)[0] for ln in blk if re.match(r"(Claude|Antigravity|OpenCode Free|OpenCode|Evidence):", ln)]
            if theads[:5] != ["Claude", "Antigravity", "OpenCode", "OpenCode Free", "Evidence"]:
                errors.append("instructions.tr.md example does not print 5 lines in order (%s): %r" % (theads, blk[0][:50]))
            tl = next((ln for ln in blk if ln.startswith("Antigravity:")), None)
            if tl is None:
                errors.append("Turkish mirror example without an Antigravity: line: %r" % blk[0][:50])
            else:
                for e in ag_line_errors(tl[len("Antigravity:"):].strip(), ag):
                    errors.append("instructions.tr.md: " + e)

    # 6 -- Rule CF1 -----------------------------------------------------------------------------
    errors.extend(dbg.selftest())
    out, ag_res, data, policy_d = dbg.derive(evidence, policy)
    base, ana, m1 = dbg.variants(data, policy_d, ag_res)
    errors.extend(dbg.check_derived(out, ana, m1))
    for what, want_lines in (("badge table", dbg.render_table(out, dbg.browser_cells(data, ag_res))),):
        i = skill.find(want_lines[0])
        if i < 0:
            errors.append("the %s header is missing from SKILL.md" % what)
            continue
        got = []
        for ln in skill[i:].split("\n"):
            if ln.startswith("|"):
                got.append(ln.rstrip())
            else:
                break
        if got != want_lines:
            for a_, b_ in zip(got, want_lines):
                if a_ != b_:
                    errors.append("%s row differs: SKILL.md %r, derived %r" % (what, a_, b_))
            if len(got) != len(want_lines):
                errors.append("%s has %d lines, derived %d" % (what, len(got), len(want_lines)))
    want_br = [[[a, k] for a, k in v["rank"]] for v in dbg.browser_cells(data, ag_res).values()]
    if policy.get("badge_cells", {}).get("browser_br1") != want_br:
        errors.append("the mirror's badge_cells.browser_br1 differs from derive_badges.browser_cells (BR1)")
    if policy.get("badge_cells", {}).get("rows") != dbg.mirror(out)["rows"] or \
            "nc1_argon_rows" in (policy.get("badge_cells") or {}):
        errors.append("the mirror's badge_cells differ from what derive_badges.py computes")
    bench = (root / "skill" / "opencode-benchmarks.md").read_text(encoding="utf-8")
    if dbg.OPEN not in bench or dbg.CLOSE not in bench:
        errors.append("opencode-benchmarks.md section 31 has no derived block")
    else:
        got_block = bench[bench.index(dbg.OPEN):bench.index(dbg.CLOSE) + len(dbg.CLOSE)]
        if got_block != dbg.derived_block():
            errors.append("opencode-benchmarks.md section 31 differs from `python scripts/derive_badges.py --sync`")
    for gone in ("SM1", "AG3"):
        if re.search(r"rule:%s\b" % gone, skill) or ("**%s ·" % gone) in skill:
            errors.append("Rule %s is still in SKILL.md; Rule CF1 replaced it" % gone)
    if "<!-- rule:CF1 -->" not in skill:
        errors.append("Rule CF1 is missing from SKILL.md")

    # 5 -- bytes ------------------------------------------------------------------------------
    size = len(skill_path.read_bytes())
    if size > CEILING:
        errors.append("skill/SKILL.md is %d bytes, ceiling %d (%d over)" % (size, CEILING, size - CEILING))

    for e in errors:
        print("ERROR [antigravity] %s" % e)
    if errors:
        print("\n%d error(s). The shipped Antigravity arm must be the arm the evidence derives." % len(errors))
        return 1
    print("antigravity OK: %d AG cells and %d badge cells derived and equal in SKILL.md, the mirror and section 31, "
          "AG-OPT confirmed, %d examples, SKILL.md %d bytes (ceiling %d)" % (len(res), len(out), n_ex, size, CEILING))
    return 0


if __name__ == "__main__":
    sys.exit(main())
