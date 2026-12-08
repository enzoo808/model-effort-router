#!/usr/bin/env python3
"""Prove that the Antigravity arm in skill/SKILL.md is the arm the data derives.

    DATA     skill/opencode-evidence.json  (`antigravity`: AA rows per picker rung, read 8 Dec 2026)
    DERIVE   scripts/derive_antigravity_rows.py
    MIRROR   evals/policy/routing_policy.json  (`antigravity`)
    RUNTIME  skill/SKILL.md                    the only file the router reads

Checks (all mechanical):

  1. The Step 4-AG table in SKILL.md and the mirror's `rows` equal what the derive
     script computes from the evidence, cell by cell (model, ✓ covers, ↑ escalation),
     and so does the one-line `D ≤ 1` pick.
  2. `AG-OPT` is ONE constant line in SKILL.md, `AG-OPT: unconfirmed` (the shipped
     default), and the mirror says the same. The user edits that line to `confirmed`
     in the installed copy after switching Antigravity data use off.
  3. Every rung the arm can write is a rung the picker lists for that model (Carbon has
     no `xhigh`), every anchor value the derivation reads exists, and the arm never
     writes a Claude model (their picker rungs have no verified mapping to AA's).
  4. Rule AG1 names every gate the mirror lists; every `Antigravity:` line in a worked
     example is `use Claude|OpenCode — ...` or a Gemini 4 model at a listed rung.
  5. SKILL.md is at most 79,000 bytes (the ceiling is not raised; room is made by moving
     text into opencode-benchmarks.md).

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

CEILING = 79000
GATE_WORDS = ["offensive security", "biology-adjacent", "computer-use", "TG1", "`latency-volume`", "512k"]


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
        want = {"model": dag.SHORT[v["model"]], "rung": v["rung"], "covers": v["covers"],
                "up": dag.SHORT[v["up"]] if v["up"] else None}
        if m != want:
            errors.append("mirror row %s %s is %s, derived %s" % (row, key, m, want))

    # 2 -- AG-OPT --------------------------------------------------------------------
    consts = re.findall(r"^AG-OPT: (\S+)$", skill, re.M)
    if consts != ["unconfirmed"]:
        errors.append("SKILL.md must carry exactly one line `AG-OPT: unconfirmed`, found %s" % consts)
    if mirror.get("ag_opt") != "unconfirmed":
        errors.append("the mirror's ag_opt is %r, expected 'unconfirmed'" % mirror.get("ag_opt"))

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
                continue
            for m in ag["models"]:
                for col in dag.COLS:
                    if col == "le1" and row != "other":
                        continue
                    if a in dag.NONRATIO:
                        continue
                    if dag.value(ag, a, m, dag.rung_for(ag, m, col)) is None:
                        errors.append("no %s value for %s at %s (row %s)" % (a, m, dag.rung_for(ag, m, col), row))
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
        agl = next((ln for ln in block if ln.startswith("Antigravity:")), None)
        if agl is None:
            errors.append("example without an Antigravity: line: %r" % block[0][:50])
            continue
        body = agl[len("Antigravity:"):].strip().replace("✅ RECOMMENDED AI · ", "")
        if body.startswith("use "):
            if not re.match(r"use (Claude|OpenCode) — ", body) or len(body.split(" — ", 1)[1].split()) > 20:
                errors.append("declined Antigravity line malformed: %r" % body)
            continue
        mm = re.match(r"(Gemini 4 (?:Neon|Carbon|Hydrogen)) · effort: (\w+)$", body)
        if not mm or mm.group(2) not in ag["models"][mm.group(1)]["picker_rungs"]:
            errors.append("example Antigravity line is not a Gemini 4 model at a picker rung: %r" % body)
    if n_ex == 0:
        errors.append("no worked examples found")

    # 5 -- bytes ------------------------------------------------------------------------------
    size = len(skill_path.read_bytes())
    if size > CEILING:
        errors.append("skill/SKILL.md is %d bytes, ceiling %d (%d over)" % (size, CEILING, size - CEILING))

    for e in errors:
        print("ERROR [antigravity] %s" % e)
    if errors:
        print("\n%d error(s). The shipped Antigravity arm must be the arm the evidence derives." % len(errors))
        return 1
    print("antigravity OK: %d cells derived and equal in SKILL.md and the mirror, AG-OPT unconfirmed, "
          "%d examples, SKILL.md %d bytes (ceiling %d)" % (len(res), n_ex, size, CEILING))
    return 0


if __name__ == "__main__":
    sys.exit(main())
