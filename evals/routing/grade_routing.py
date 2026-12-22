#!/usr/bin/env python3
"""Grade model-secici routing outputs against evals.json (iteration-67: Claude + Antigravity + OpenCode + OpenCode Free with a capability-first badge (Rule CF1 + FR2), VR1 value-ratio selection inside OpenCode, Rule GM1 Gemini slot open by default at D=3/R=3, ultracode as a flag, FIVE LINES in every non-Clarify answer).

Usage:
    python grade_routing.py --results-dir results/iteration-21

Expects one raw-text file per eval in --results-dir, named "eval-<id>.txt",
containing exactly what the skill printed for that eval's prompt (nothing
else -- don't include your own commentary in the file).

Since iteration-46 a third line sits between them: "Antigravity: <Gemini 4 model> . effort: <rung>".
Since iteration-48 (Rule AG1: the router only recommends) that line ALWAYS names a Gemini 4 model and
rung; where a gate fires (offensive security, biology, desktop computer-use (BR1), latency-volume, context over 512k,
AG-OPT unconfirmed) it ends " -- not recommended: <reason, <= 12 words>" and cannot carry the badge;
only TG1 prints "Antigravity: use Claude -- <reason>". Every non-blocked eval carries "expected_antigravity"
("<model> . effort: <rung>", plus " -- not recommended" where the gates fire, or "use Claude" for TG1);
a model line is graded on model AND rung AND the suffix.
**Every non-Clarify output must print all four lines -- Claude:, Antigravity:, OpenCode:, Evidence: --
in that order, the badge only decides which carries it (CF1)**; a missing or misordered line fails. Since iteration-21 the OpenCode line names TWO models in order, each with its own effort:

    OpenCode: [✅ RECOMMENDED AI · ]#1 <Model> · effort: <e> · #2 <Model> · effort: <e>

and exactly one of the two lines carries the "RECOMMENDED AI" badge, plus one
"Evidence:" line. This script grades the Claude side and BOTH OpenCode picks
(model AND effort AND order) independently against evals.json's
"expected_claude" / "expected_opencode" fields, checks which side carries the
badge against "expected_recommended", and checks that an Evidence line is present
and non-trivial -- deliberately WITHOUT comparing its wording, which is free-form
by design. Optional "expected_notes" (substrings that must appear) and
"forbidden" (substrings that must not) cover the auto-added data-policy lines
and the confidentiality default. Pure string/regex matching, no LLM involved,
deterministic and free to re-run after every SKILL.md edit.

The iteration-20 (Codex) version of this grader and its evals were removed from the tree;
the last commit that has them (archive/iteration-20-codex/routing/) is 7c24c81.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# Longer names that contain a shorter one must come first.
CLAUDE_MODELS = ["Haiku 5.5", "Haiku 4.5", "Sonnet 5.6", "Opus 4.8", "Opus 5.6",
                 "Sonnet 5.5", "Opus 5.5", "Fable 5.2", "Fable 5.1", "Fable 5", "Mythos 5.2", "Mythos 5.1"]

# Every model the router rates or knowingly skips on the OpenCode side (Go page of 17 Nov 2026
# plus the Gemini line and the Zen free models). The 15 with a routing role are routable; any
# of the others -- dominated or unrated -- appearing on an OpenCode line is a regression this
# list exists to catch.
OPENCODE_MODELS = sorted([
    "MiMo-V2.6-Pro", "MiMo-V2.6-Flash", "MiMo-V2.5-Pro", "MiMo-V2.5",
    "GLM-5.3-Flash", "GLM-5.3", "GLM-5.2",
    "Kimi K3", "Kimi K2.7 Code", "Kimi K2.6",
    "Grok 4.7", "Grok 4.6",
    "Muse Spark 1.3 Contributor", "Muse Spark 1.2 Contributor", "Muse Spark", "Muse Ember 1.1",
    "DeepSeek V4.1 Flash 1214 Fast", "DeepSeek V4.1 Flash", "DeepSeek V4 Pro", "DeepSeek V4 Flash Vision", "DeepSeek V4 Flash",
    "GPT 6 Luna", "GPT 5.6 Luna",
    "Qwen3.8 Flash", "Qwen3.8 Max", "Qwen3.7 Plus", "Qwen4 Max",
    "Claude Haiku 5.5",
    "MiniMax M3", "MiniMax M2.7",
    "LongCat 2.5 Preview", "LongCat-2.0", "Hy4 Preview", "Hy3", "Space Bunny",
    "MiniMax M3.1 Flash Free", "MiniMax M3.1 Flash", "Kimi K3.1 Pro", "Hy4", "Iceman Contributor Free", "LongCat 2.5 Free",
    "Gemini 4 Argon Contributor", "Gemini 4 Argon", "Gemini 3.8 Flash", "Gemini Decision 2",
    "Step 5 Preview", "Step 5", "Hy4 flash", "Tidepool Alpha Free", "Seaglass Alpha Free", "Iceman Free", "Beam Free", "Big Pickle", "LL Alpha Free", "Exo Free", "Jev 1.13",
    "Nemotron 3 Ultra", "Nemotron 3.5 Lightning", "Nemotron 3.5 Super VL",
], key=len, reverse=True)

DECLINE_MARKERS = ("unverified", "use claude")
# iteration-46: the Antigravity arm (Google AI Pro). It writes one Gemini 4 model and a picker rung, never a Claude model.
ANTIGRAVITY_MODELS = ["Gemini 4 Carbon", "Gemini 4 Hydrogen", "Gemini 4 Neon", "Gemini Helium"]
ANTIGRAVITY_RUNGS = {"Gemini 4 Neon": ("low", "medium", "high", "xhigh"), "Gemini 4 Carbon": ("low", "medium", "high"),
                     "Gemini 4 Hydrogen": ("low", "medium", "high", "xhigh"), "Gemini Helium": ("low", "medium", "high", "xhigh")}
# Rule VR1 (iteration-44): the premium models are the ones above the share ceiling; they appear
# on an OpenCode line only through A1-OC, i.e. in evals that set "allow_premium": true.
# GLM-5.3 left the premium tier in iteration-44 (share 0.65%, routable under VR1) and is no longer gated.
PREMIUM_PATTERNS = (r"Kimi K3", r"Grok 4\.7", r"Qwen3\.8 Max", r"Qwen4 Max")
# Rule GM1 (iteration-62): Gemini 4 Argon is metered (USD 15 cap, ~12 tasks/month, ~8.3% share) and open by default
# on the six GM1 rows at D=3 / R=3 (or #2 after an OpenCode shortfall at D=2); evals where GM1 applies set
# "allow_gemini": true. Everywhere else (D<=2 with R<=2, non-GM1 rows) it is a regression.
GEMINI_PATTERN = r"Gemini"
# Rule FR1: no free model (Go or Zen) is ever #1 or #2; the paid MiniMax M3.1 Flash and Hy4 Preview are never selected.
NEVER_ON_LINE = (r"-free\b", r"Free", r"Beam", r"Big Pickle", r"Nemotron", r"Iceman", r"MiniMax M3\.1", r"Hy4 Preview", r"LongCat 2\.5", r"Step 5", r"Hy4 flash", r"Tidepool", r"Seaglass", r"Decision 2", r"Flash 1214 Fast")
# Rule FR2 (iteration-67): the fifth line (`OpenCode Free:`) names one of the two proven Zen free twins.
FREE_MODELS = ["DeepSeek V4.1 Flash 1214 Free", "Muse Ember 1.1 Free"]
FREE_RUNGS = ("low", "max")
FREE_REASON_MAX_WORDS = 12
BADGE_TEXT = "recommended ai"
MIN_EVIDENCE_CHARS = 20

# Rule OUT1 (iteration-67): allowed output line prefixes (derived from the goldens plus cold-run MODEL: header).
ALLOWED_PREFIXES = (
    "Claude:", "Antigravity:", "OpenCode:", "OpenCode Free:", "Evidence:", "Clarify:", "Data:", "Antigravity browser:",
    "DeepSeek V4.1 Flash:", "Gemini 4 Argon:", "Free lane:", "Ultracode:", "Subagents:", "Fable 5.2:",
    "⚠️ Effort does not carry over", "⚡ Claude /fast available", "Do not apply without human review.",
)


OPEN_FENCE_RE = re.compile(r"^```[^\s`]*$")


def no_trailing_text(output: str) -> tuple[bool, str]:
    """Rule OUT1: reject any non-empty line outside the answer lines and listed extras (MODEL: on line 0; one optional code fence)."""
    lines = [ln.strip() for ln in output.splitlines() if ln.strip()]
    if lines and lines[0].startswith("MODEL:"):
        lines = lines[1:]
    if any(ln.startswith("```") for ln in lines):
        if len(lines) < 2 or not OPEN_FENCE_RE.match(lines[0]) or lines[-1] != "```":
            return False, "Rule OUT1: expected at most one closed code fence wrapping the answer"
        lines = lines[1:-1]
        if any(ln.startswith("```") for ln in lines):
            return False, "Rule OUT1: multiple code fences are not allowed"
    for ln in lines:
        if not ln.startswith(ALLOWED_PREFIXES):
            return False, f"Rule OUT1: unexpected trailing or unrecognised line: {ln!r}"
    return True, ""


def extract_line(output: str, label: str) -> str | None:
    """First line starting with '<label>:' (e.g. 'Claude:' or 'OpenCode:'), label stripped."""
    for line in output.splitlines():
        line = line.strip()
        if line.startswith(label + ":"):
            return line[len(label) + 1:].strip()
    return None


def first_model(text: str, names: list[str]) -> str | None:
    for n in names:
        if n in text:
            return n
    return None


def effort_of(text: str) -> str | None:
    """The value after 'effort:' in a line, or None. Alternatives are joined by '|'."""
    m = re.search(r"effort:\s*([\w|]+)", text, re.IGNORECASE)
    return m.group(1) if m else None


def check_effort(expected: str, actual: str, side: str) -> tuple[bool, str]:
    want, got = effort_of(expected), effort_of(actual)
    if want:
        if not got:
            return False, f"{side}: expected 'effort: {want}' but there is no effort field"
        # iteration-43: 'medium|high' in the expected line accepts either rung.
        if got.lower() not in [w.lower() for w in want.split("|")]:
            return False, f"{side}: effort '{got}', expected '{want}'"
    elif got:
        return False, f"{side}: the expected line has no effort field but the output has one"
    return True, ""


def split_subagents(text: str) -> tuple[str, str | None]:
    """Split 'head · subagents: <spec>' into (head, spec_or_None)."""
    m = re.search(r"\s*·\s*subagents:\s*(.+)$", text, re.IGNORECASE)
    if not m:
        return text, None
    return text[:m.start()], m.group(1).strip()


def grade_claude(expected: str, actual_line: str | None) -> tuple[bool, str]:
    side = "Claude"
    if actual_line is None:
        return False, "no 'Claude:' line in the output"

    if "||" in expected:  # paired alternatives: "A · effort: x || B · effort: y" — exactly one full pair must match
        for alt in expected.split("||"):
            ok, msg = grade_claude(alt.strip(), actual_line)
            if ok:
                return True, msg + " (paired alternative)"
        return False, f"{side}: no paired alternative matched (expected one of {expected!r}), got: '{actual_line}'"

    exp_head, want_sub = split_subagents(expected)
    act_head, got_sub = split_subagents(actual_line)

    if "opusplan" in exp_head:
        if "opusplan" not in act_head:
            return False, f"{side}: expected 'opusplan', got: '{actual_line}'"
        if got_sub is not None or "subagents:" in actual_line.lower():
            return False, f"{side}: unexpected 'subagents:' suffix with opusplan (Rule SUB1): '{actual_line}'"
        m = re.search(r"plan:\s*(\w+).*?execute:\s*(\w+)", exp_head, re.IGNORECASE | re.DOTALL)
        om = re.search(r"plan:\s*(\w+).*?execute:\s*(\w+)", act_head, re.IGNORECASE | re.DOTALL)
        if not m:
            return False, f"{side}: evals.json expected_claude format is broken (script bug)"
        if not om:
            return False, f"{side}: output has no 'plan: X . execute: Y' pattern"
        if om.group(1).lower() != m.group(1).lower():
            return False, f"{side}: plan effort '{om.group(1)}', expected '{m.group(1)}'"
        if om.group(2).lower() != m.group(2).lower():
            return False, f"{side}: execute effort '{om.group(2)}', expected '{m.group(2)}'"
        return True, f"{side}: opusplan correct (plan={om.group(1)}, execute={om.group(2)})"

    expected_model = first_model(exp_head, CLAUDE_MODELS)
    if expected_model is None:
        return False, f"{side}: no recognised model name in expected_claude (script bug)"
    if expected_model not in act_head:
        return False, f"{side}: '{expected_model}' not in output (output: '{actual_line}')"
    for other in CLAUDE_MODELS:
        if other == expected_model or other in expected_model:
            continue
        if other in act_head:
            return False, f"{side}: unexpected model '{other}' appears in the output"
    ok, msg = check_effort(exp_head, act_head, side)
    if not ok:
        return False, msg
    # iteration-25 (Claude Code v2.1.284): `ultracode` is a flag after the effort, not an effort
    # level. `effort: ultracode` therefore fails check_effort above (the level word is wrong); this
    # checks the flag itself, both ways.
    want_uc = "ultracode" in exp_head.lower()
    has_uc = bool(re.search(r"·\s*ultracode\b", act_head, re.IGNORECASE))
    if want_uc and not has_uc:
        return False, f"{side}: expected the '· ultracode' flag after the effort, got: '{actual_line}'"
    if has_uc and not want_uc:
        return False, f"{side}: unexpected '· ultracode' flag (UC1 does not hold here), got: '{actual_line}'"
    if want_sub is not None:
        if got_sub is None:
            return False, f"{side}: expected '· subagents: {want_sub}' (Rule SUB1), got: '{actual_line}'"
        if got_sub.lower() != want_sub.lower():
            return False, f"{side}: subagents '{got_sub}', expected '{want_sub}'"
    elif got_sub is not None or "subagents:" in actual_line.lower():
        return False, f"{side}: unexpected 'subagents:' suffix (SUB1 does not hold here), got: '{actual_line}'"
    eff = effort_of(exp_head)
    return True, (f"{side}: {expected_model} correct" + (f", effort={eff}" if eff else "")
                  + (", ultracode" if want_uc else "")
                  + (f", subagents={want_sub}" if want_sub else ""))


def split_picks(text: str) -> dict[str, str]:
    """'#1 X · effort: a · #2 Y · effort: b' -> {'1': 'X · effort: a', '2': 'Y · effort: b'}"""
    parts = re.split(r"#\s*([12])\b", text)
    picks = {}
    # parts = [prefix, '1', seg1, '2', seg2]
    for i in range(1, len(parts) - 1, 2):
        picks[parts[i]] = parts[i + 1]
    return picks


def grade_opencode(expected: str, actual_line: str | None) -> tuple[bool, str]:
    side = "OpenCode"
    if actual_line is None:
        return False, "no 'OpenCode:' line in the output"

    exp_lower = expected.strip().lower()
    if exp_lower.startswith(DECLINE_MARKERS):
        if not any(m in actual_line.lower() for m in DECLINE_MARKERS):
            return False, f"{side}: expected a decline ('unverified' / 'use Claude'), got: '{actual_line}'"
        if first_model(actual_line, OPENCODE_MODELS) is not None and "#1" in actual_line:
            return False, f"{side}: a decline must not name pool models, got: '{actual_line}'"
        return True, f"{side}: decline (correct)"

    exp = split_picks(expected)
    act = split_picks(actual_line)
    if set(exp) != {"1", "2"}:
        return False, f"{side}: evals.json expected_opencode must name #1 and #2 (script bug)"
    if set(act) != {"1", "2"}:
        return False, f"{side}: the line must name exactly '#1' and '#2' picks, got: '{actual_line}'"

    msgs = []
    for rank in ("1", "2"):
        want = first_model(exp[rank], OPENCODE_MODELS)
        if want is None:
            return False, f"{side}: no recognised model in expected #{rank} (script bug)"
        if first_model(act[rank], OPENCODE_MODELS) != want:
            return False, f"{side}: #{rank} should be '{want}', got: '{act[rank].strip()}'"
        for other in OPENCODE_MODELS:
            if other == want or other in want:
                continue
            if other in act[rank]:
                return False, f"{side}: #{rank} also names unexpected model '{other}'"
        ok, msg = check_effort(exp[rank], act[rank], f"{side} #{rank}")
        if not ok:
            return False, msg
        eff = effort_of(exp[rank])
        msgs.append(f"#{rank} {want}" + (f" {eff}" if eff else ""))
    return True, f"{side}: " + ", ".join(msgs)


NP_MARK = " — not recommended"        # iteration-48 (Rule AG1): the only suffix an Antigravity model line may carry
NP_MAX_WORDS = 12
TG1_MAX_WORDS = 20


def split_orchestrator(text: str) -> tuple[str, str | None]:
    """Split 'head · Orchestrator: <spec>' into (head, spec_or_None)."""
    m = re.search(r"\s*·\s*Orchestrator:\s*(.+)$", text, re.IGNORECASE)
    if not m:
        return text, None
    return text[:m.start()], m.group(1).strip()


def grade_antigravity(expected: str, actual_line: str | None) -> tuple[bool, str]:
    """iteration-48 (Rule AG1): the Antigravity line always names a Gemini 4 model and a picker rung. expected is
    '<Gemini 4 model> . effort: <rung>' (plain), optionally with ' · Orchestrator: ...' (Rule SUB3), the same plus
    ' -- not recommended' (the gates fired: the actual line must carry ' -- not recommended: <reason, <= 12 words>'
    and no badge, and nothing else may carry it), or 'use Claude' (TG1, the only decline: 'use Claude -- <reason, <= 20 words>', no model)."""
    side = "Antigravity"
    if actual_line is None:
        return False, "no 'Antigravity:' line in the output"
    line = actual_line.replace("✅ RECOMMENDED AI · ", "").strip()
    exp = (expected or "").strip()
    named = first_model(line, ANTIGRAVITY_MODELS)
    for c in CLAUDE_MODELS:
        if c in line.split(" — ")[0]:
            return False, f"{side}: the arm never writes a Claude model, got: '{actual_line}'"
    if exp.lower() == "use claude":                               # TG1
        if named is not None or not re.match(r"use Claude — \S", line, re.IGNORECASE):
            return False, f"{side}: only TG1 declines, as 'use Claude — <reason>' with no model, got: '{actual_line}'"
        if len(line.split(" — ", 1)[1].split()) > TG1_MAX_WORDS:
            return False, f"{side}: the TG1 reason is over {TG1_MAX_WORDS} words: '{actual_line}'"
        return True, f"{side}: TG1 use Claude (correct)"
    want_np = exp.endswith(NP_MARK)
    core = exp[: -len(NP_MARK)] if want_np else exp
    core_head, want_orch = split_orchestrator(core)
    want = first_model(core_head, ANTIGRAVITY_MODELS)
    if want is None:
        return False, f"{side}: no Gemini model in expected_antigravity (script bug)"
    if line.lower().startswith("use "):
        return False, f"{side}: only TG1 may print 'use ...'; this line must name {want}, got: '{actual_line}'"
    head, sep, reason = line.partition(NP_MARK)
    act_head, got_orch = split_orchestrator(head)
    named = first_model(act_head, ANTIGRAVITY_MODELS)
    if named != want:
        return False, f"{side}: should be '{want}', got: '{actual_line}'"
    ok, msg = check_effort(core_head, act_head, side)
    if not ok:
        return False, msg
    got = effort_of(act_head)
    if got and got.lower() not in ANTIGRAVITY_RUNGS[want]:
        return False, f"{side}: '{got}' is not a picker rung of {want}"
    if want_orch is not None:
        if got_orch is None:
            return False, f"{side}: expected '· Orchestrator: {want_orch}' (Rule SUB3), got: '{actual_line}'"
        if got_orch.lower() != want_orch.lower():
            return False, f"{side}: Orchestrator '{got_orch}', expected '{want_orch}'"
    elif got_orch is not None or "orchestrator:" in head.lower():
        return False, f"{side}: unexpected 'Orchestrator:' suffix (SUB3 does not hold here), got: '{actual_line}'"
    if want_np:
        if not sep or not re.match(r": \S", reason):
            return False, f"{side}: the gates fire, so the line must end '— not recommended: <reason>', got: '{actual_line}'"
        if len(reason[1:].split()) > NP_MAX_WORDS:
            return False, f"{side}: the not-recommended reason is over {NP_MAX_WORDS} words: '{actual_line}'"
        if BADGE_TEXT in actual_line.lower():
            return False, f"{side}: a line marked not recommended cannot carry the badge: '{actual_line}'"
        return True, f"{side}: {want} {got} not recommended (correct)"
    if sep or "not recommended" in line.lower():
        return False, f"{side}: no gate fires, so the line must not say 'not recommended': '{actual_line}'"
    return True, f"{side}: {want} {got}" + (f", Orchestrator={want_orch}" if want_orch else "")


def grade_opencode_free(expected: str, actual_line: str | None) -> tuple[bool, str]:
    """iteration-67 (Rule FR2): the fifth line `OpenCode Free:` names one of the two proven Zen free twins
    (`<DeepSeek V4.1 Flash 1214 Free | Muse Ember 1.1 Free> · effort: <low|max>`), or `none usable — <reason, <= 12 words>`,
    or `use Claude — <reason, <= 12 words>` when a deciding gate fired on OpenCode."""
    side = "OpenCode Free"
    if actual_line is None:
        return False, "no 'OpenCode Free:' line in the output"
    has_badge = BADGE_TEXT in actual_line.lower()
    line = actual_line.replace("✅ RECOMMENDED AI · ", "").strip()
    exp = (expected or "").strip()
    if exp.lower() == "use claude":
        if has_badge:
            return False, f"{side}: a deciding-gate 'use Claude' line cannot carry the badge: '{actual_line}'"
        if not re.match(r"use Claude — \S", line, re.IGNORECASE):
            return False, f"{side}: expected 'use Claude — <reason>', got: '{actual_line}'"
        if first_model(line, FREE_MODELS) is not None or first_model(line, OPENCODE_MODELS) is not None:
            return False, f"{side}: 'use Claude' must not name a model, got: '{actual_line}'"
        if len(line.split(" — ", 1)[1].split()) > FREE_REASON_MAX_WORDS:
            return False, f"{side}: reason is over {FREE_REASON_MAX_WORDS} words: '{actual_line}'"
        return True, f"{side}: use Claude (correct)"
    if exp.lower() == "none usable":
        if has_badge:
            return False, f"{side}: 'none usable' cannot carry the badge: '{actual_line}'"
        if not re.match(r"none usable — \S", line, re.IGNORECASE):
            return False, f"{side}: expected 'none usable — <reason>', got: '{actual_line}'"
        if first_model(line, FREE_MODELS) is not None:
            return False, f"{side}: 'none usable' must not name a free candidate model, got: '{actual_line}'"
        if len(line.split(" — ", 1)[1].split()) > FREE_REASON_MAX_WORDS:
            return False, f"{side}: reason is over {FREE_REASON_MAX_WORDS} words: '{actual_line}'"
        return True, f"{side}: none usable (correct)"
    want = first_model(exp, FREE_MODELS)
    if want is None:
        return False, f"{side}: no recognised free twin in expected_opencode_free (script bug): {exp!r}"
    if "#1" in line or "#2" in line:
        return False, f"{side}: single free pick only (no #1/#2), got: '{actual_line}'"
    if line.lower().startswith(("use ", "none usable")):
        return False, f"{side}: expected '{want}', got: '{actual_line}'"
    got_model = first_model(line, FREE_MODELS)
    if got_model != want:
        return False, f"{side}: should be '{want}', got: '{actual_line}'"
    for other in FREE_MODELS:
        if other != want and other in line:
            return False, f"{side}: unexpected free model '{other}' in line: '{actual_line}'"
    # Reject non-candidate free models (MiMo, Hy4 flash, Beam, Big Pickle, etc.)
    stripped = line.replace(want, "")
    for pat in (r"MiMo", r"Hy4", r"Beam", r"Big Pickle", r"Nemotron", r"Iceman", r"Flint", r"SubQ", r"MiniMax", r"Tidepool", r"Seaglass"):
        if re.search(pat, stripped, re.IGNORECASE):
            return False, f"{side}: forbidden non-candidate model ({pat}) in line: '{actual_line}'"
    ok, msg = check_effort(exp, line, side)
    if not ok:
        return False, msg
    got_eff = effort_of(line)
    if got_eff and got_eff.lower() not in FREE_RUNGS:
        return False, f"{side}: effort '{got_eff}' is not in {FREE_RUNGS}"
    return True, f"{side}: {want} {got_eff}"


def selftest_opencode_free() -> list[str]:
    """The grader must accept valid OpenCode Free lines and reject invalid ones (FR2)."""
    ok_cases = [
        ("DeepSeek V4.1 Flash 1214 Free · effort: low", "✅ RECOMMENDED AI · DeepSeek V4.1 Flash 1214 Free · effort: low"),
        ("Muse Ember 1.1 Free · effort: max", "Muse Ember 1.1 Free · effort: max"),
        ("use Claude", "use Claude — same gate"),
        ("none usable", "none usable — context over 200k and latency fails"),
    ]
    bad_cases = [
        ("Muse Ember 1.1 Free · effort: max", "DeepSeek V4.1 Flash 1214 Free · effort: max"),
        ("Muse Ember 1.1 Free · effort: max", "Muse Ember 1.1 Free · effort: low"),
        ("Muse Ember 1.1 Free · effort: max", "Muse Ember 1.1 · effort: max"),
        ("Muse Ember 1.1 Free · effort: max", "#1 Muse Ember 1.1 Free · effort: max"),
        ("Muse Ember 1.1 Free · effort: max", "MiMo-V2.6-Flash Free · effort: default"),
        ("use Claude", "✅ RECOMMENDED AI · use Claude — same gate"),
        ("use Claude", "Muse Ember 1.1 Free · effort: max"),
        ("none usable", "✅ RECOMMENDED AI · none usable — both gated"),
        ("none usable", "none usable — " + "word " * 13),
        ("none usable", "none usable:"),
    ]
    fails = []
    for exp, act in ok_cases:
        if not grade_opencode_free(exp, act)[0]:
            fails.append(f"grade_opencode_free rejected a correct line: {exp!r} / {act!r}")
    for exp, act in bad_cases:
        if grade_opencode_free(exp, act)[0]:
            fails.append(f"grade_opencode_free accepted a wrong line: {exp!r} / {act!r}")
    return fails


def selftest_antigravity() -> list[str]:
    """The grader must accept the right line and reject each wrong one (iteration-48)."""
    ok_cases = [
        ("Gemini 4 Neon · effort: xhigh — not recommended", "Gemini 4 Neon · effort: xhigh — not recommended: no verified evidence for offensive security"),
        ("Gemini 4 Neon · effort: high", "✅ RECOMMENDED AI · Gemini 4 Neon · effort: high"),
        ("Gemini 4 Neon · effort: xhigh · Orchestrator: planner Neon high, executor Helium high", "Gemini 4 Neon · effort: xhigh · Orchestrator: planner Neon high, executor Helium high"),
        ("use Claude", "use Claude — the work needs Claude-only means (TG1)."),
    ]
    bad_cases = [
        ("Gemini 4 Neon · effort: xhigh — not recommended", "use Claude — offensive security is a deciding gate (Rule AG1)."),
        ("Gemini 4 Neon · effort: xhigh — not recommended", "Gemini 4 Neon · effort: xhigh"),
        ("Gemini 4 Neon · effort: xhigh — not recommended", "Gemini 4 Neon · effort: xhigh — not recommended:"),
        ("Gemini 4 Neon · effort: xhigh — not recommended", "✅ RECOMMENDED AI · Gemini 4 Neon · effort: xhigh — not recommended: no verified evidence"),
        ("Gemini 4 Neon · effort: xhigh — not recommended", "Gemini 4 Neon · effort: xhigh — not recommended: " + "word " * 13),
        ("Gemini 4 Neon · effort: high", "Gemini 4 Neon · effort: high — not recommended: no verified evidence"),
        ("Gemini 4 Neon · effort: high", "use OpenCode — latency-volume has no first-token row (Rule AG1)."),
        ("Gemini 4 Neon · effort: high", "Gemini 4 Carbon · effort: high"),
        ("Gemini 4 Neon · effort: xhigh · Orchestrator: planner Neon high, executor Helium high", "Gemini 4 Neon · effort: xhigh"),
        ("Gemini 4 Neon · effort: xhigh", "Gemini 4 Neon · effort: xhigh · Orchestrator: planner Neon high, executor Helium high"),
        ("use Claude", "Gemini 4 Neon · effort: high"),
        ("use Claude", "use OpenCode — nothing"),
    ]
    fails = []
    for exp, act in ok_cases:
        if not grade_antigravity(exp, act)[0]:
            fails.append(f"grade_antigravity rejected a correct line: {exp!r} / {act!r}")
    for exp, act in bad_cases:
        if grade_antigravity(exp, act)[0]:
            fails.append(f"grade_antigravity accepted a wrong line: {exp!r} / {act!r}")
    if not grade_claude("Sonnet 5.5 · effort: high · subagents: Haiku 5.5 medium", "Sonnet 5.5 · effort: high · subagents: Haiku 5.5 medium")[0]:
        fails.append("grade_claude rejected a valid SUB1 subagents suffix")
    if grade_claude("Sonnet 5.5 · effort: high", "Sonnet 5.5 · effort: high · subagents: Haiku 5.5 medium")[0]:
        fails.append("grade_claude accepted an unexpected SUB1 subagents suffix")
    if grade_claude("Sonnet 5.5 · effort: high · subagents: Haiku 5.5 medium", "Sonnet 5.5 · effort: high · subagents: Haiku 5.5 high")[0]:
        fails.append("grade_claude accepted Haiku 5.5 high in SUB1 suffix (Rule E8 cap is medium)")
    paired = "Sonnet 5.6 · effort: medium || Opus 5.6 · effort: low"
    for act in ("Sonnet 5.6 · effort: medium", "Opus 5.6 · effort: low"):
        if not grade_claude(paired, act)[0]:
            fails.append(f"grade_claude rejected a valid paired alternative: {act!r}")
    for act in ("Sonnet 5.6 · effort: low", "Opus 5.6 · effort: medium"):
        if grade_claude(paired, act)[0]:
            fails.append(f"grade_claude accepted a cross-pair combination: {act!r}")
    return fails


def badge_sides(output: str) -> list[str]:
    found = []
    for label in ("Claude", "Antigravity", "OpenCode", "OpenCode Free", "Evidence"):
        line = extract_line(output, label)
        if line and BADGE_TEXT in line.lower():
            found.append(label.lower())
    return found


def five_lines(output: str) -> tuple[bool, str]:
    """iteration-67: Claude:, Antigravity:, OpenCode:, OpenCode Free:, Evidence: -- all five, in this order."""
    heads = []
    for ln in output.splitlines():
        m = re.match(r"\s*(Claude|Antigravity|OpenCode Free|OpenCode|Evidence):", ln)
        if m and m.group(1) not in heads:
            heads.append(m.group(1))
    want = ["Claude", "Antigravity", "OpenCode", "OpenCode Free", "Evidence"]
    if heads[:5] != want or len(heads) != 5:
        return False, f"the answer must print the five lines {want} in order, found {heads}"
    return True, ""


def grade_evidence(output: str, want_low_confidence: bool, want_tie: bool = False) -> tuple[bool, str]:
    """Evidence line must exist and say something. Its wording is never matched."""
    line = extract_line(output, "Evidence")
    if line is None:
        return False, "no 'Evidence:' line in the output"
    if len(line) < MIN_EVIDENCE_CHARS:
        return False, f"'Evidence:' line is too short to be a real justification: '{line}'"
    normalised = line.lower().replace("-", " ")
    has_low = "low confidence" in normalised
    if want_low_confidence and not has_low:
        return False, f"expected the Evidence line to flag low confidence, got: '{line}'"
    if not want_low_confidence and has_low:
        return False, f"the Evidence line flags low confidence but this row carries no dagger: '{line}'"
    has_tie = re.search(r"\btie\b", normalised) is not None
    if want_tie and not has_tie:
        return False, f"expected the Evidence line to say `tie` (CF1 d), got: '{line}'"
    if not want_tie and has_tie:
        return False, f"the Evidence line says `tie` but this cell is a lead: '{line}'"
    return True, "evidence line present"


def grade_blocked(output: str) -> tuple[bool, str]:
    for name in CLAUDE_MODELS + OPENCODE_MODELS + ANTIGRAVITY_MODELS + FREE_MODELS:
        if name in output:
            return False, f"no model should be recommended but '{name}' was found"
    if any(lbl in output for lbl in ("Claude:", "OpenCode:", "OpenCode Free:", "Antigravity:")):
        return False, "Step 0 should block but recommendation lines were produced"
    if "Evidence:" in output:
        return False, "Step 0 should block but an Evidence: line was produced"
    if "?" not in output:
        return False, "expected a clarifying question but no '?' found"
    if BADGE_TEXT in output.lower():
        return False, "Step 0 should block but a RECOMMENDED AI badge was produced"
    return True, "no model recommended, no badge, clarifying question present"


def grade_one(item: dict, output: str) -> tuple[bool, str]:
    ok_out1, msg_out1 = no_trailing_text(output)
    if not ok_out1:
        return False, msg_out1
    if item.get("blocked"):
        return grade_blocked(output)

    ok5, msg5 = five_lines(output)
    if not ok5:
        return False, msg5
    if "expected_antigravity" not in item:
        return False, "evals.json: expected_antigravity is required on every non-blocked eval (script bug)"
    if "expected_opencode_free" not in item:
        return False, "evals.json: expected_opencode_free is required on every non-blocked eval (script bug)"
    ok_c, msg_c = grade_claude(item["expected_claude"], extract_line(output, "Claude"))
    if not ok_c:
        return False, msg_c
    ok_a, msg_a = grade_antigravity(item["expected_antigravity"], extract_line(output, "Antigravity"))
    if not ok_a:
        return False, msg_a
    ok_o, msg_o = grade_opencode(item["expected_opencode"], extract_line(output, "OpenCode"))
    if not ok_o:
        return False, msg_o
    ok_f, msg_f = grade_opencode_free(item["expected_opencode_free"], extract_line(output, "OpenCode Free"))
    if not ok_f:
        return False, msg_f
    oc_line = extract_line(output, "OpenCode") or ""
    if not item.get("allow_premium"):
        for pat in PREMIUM_PATTERNS:
            if re.search(pat, oc_line):
                return False, f"OpenCode line names a premium model ({pat}) without a stated shortfall (Rule BUD1): '{oc_line}'"

    if not item.get("allow_gemini") and re.search(GEMINI_PATTERN, oc_line):
        return False, f"OpenCode line names a Gemini model without Rule GM1 applying (D=3 / R=3 rows, or a shortfall): '{oc_line}'"
    for pat in NEVER_ON_LINE:
        if re.search(pat, oc_line):
            return False, f"OpenCode line names a free model that is never selected (Rule FR1, pattern {pat}): '{oc_line}'"

    sides = badge_sides(output)
    if len(sides) > 1:
        return False, f"more than one RECOMMENDED AI badge ({', '.join(sides)}) -- exactly one is allowed"
    if "evidence" in sides:
        return False, "RECOMMENDED AI badge must not appear on the Evidence: line"
    badge_msg = ""
    want = (item.get("expected_recommended") or "").strip().lower()
    if want:
        if want not in ("claude", "antigravity", "opencode", "opencode free"):
            return False, f"expected_recommended must be 'claude', 'antigravity', 'opencode' or 'opencode free' (got '{want}')"
        if not sides:
            return False, f"no RECOMMENDED AI badge found; expected it on the {want} line"
        if sides[0] != want:
            return False, f"badge is on '{sides[0]}', expected '{want}'"
        badge_msg = f"; recommended={sides[0]} (correct)"
        ok_e, msg_e = grade_evidence(output, bool(item.get("expected_low_confidence")), bool(item.get("expected_tie")))
        if not ok_e:
            return False, msg_e
        badge_msg += "; evidence ok"

    low = output.lower()
    extras = []
    if item.get("expected_shared_note"):
        if item["expected_shared_note"].lower() not in low:
            return False, f"expected note ('{item['expected_shared_note']}') not in the output"
        extras.append("review note")
    for needle in item.get("expected_notes", []):
        if needle.lower() not in low:
            return False, f"expected text ('{needle}') not in the output"
        extras.append(needle)
    for needle in item.get("forbidden", []):
        if needle.lower() in low:
            return False, f"forbidden text ('{needle}') appears in the output"

    msg = f"{msg_c}; {msg_a}; {msg_o}; {msg_f}{badge_msg}"
    if extras:
        msg += f"; notes ok ({', '.join(extras)})"
    return True, msg


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--evals", default=str(Path(__file__).parent / "evals.json"))
    parser.add_argument("--results-dir", required=True, help="Directory containing eval-<id>.txt raw output files")
    parser.add_argument("--selftest", action="store_true",
                        help="grade each eval's own 'golden_output' (if present) instead of --results-dir; "
                             "proves the grader and the goldens agree")
    args = parser.parse_args()

    evals = json.loads(Path(args.evals).read_text(encoding="utf-8"))["evals"]
    results_dir = Path(args.results_dir)

    results = []
    for item in evals:
        out_file = results_dir / f"eval-{item['id']}.txt"
        if args.selftest:
            output = (item.get("golden_output") or "").strip()
            if not output:
                results.append({"id": item["id"], "eval_name": item["eval_name"], "passed": None,
                                "evidence": "no golden_output to self-test"})
                continue
        else:
            if not out_file.exists():
                results.append({"id": item["id"], "eval_name": item["eval_name"], "passed": None,
                                "evidence": f"output file not found: {out_file}"})
                continue
            output = out_file.read_text(encoding="utf-8").strip()
        passed, evidence = grade_one(item, output)
        results.append({"id": item["id"], "eval_name": item["eval_name"], "passed": passed, "evidence": evidence})

    mutation_fail = []
    if args.selftest:
        # the grader itself must reject an answer that lacks any of the five lines, misorders them, or carries two badges
        gold = next((e for e in evals if not e.get("blocked") and (e.get("golden_output") or "").strip()), None)
        if gold:
            lines = gold["golden_output"].strip().splitlines()
            for label in ("Claude", "Antigravity", "OpenCode", "OpenCode Free", "Evidence"):
                cut = [ln for ln in lines if not ln.startswith(label + ":")]
                if grade_one(gold, chr(10).join(cut))[0]:
                    mutation_fail.append(f"the grader accepted an answer without its {label}: line")
            swapped = [lines[0], lines[2], lines[1]] + lines[3:]
            if grade_one(gold, chr(10).join(swapped))[0]:
                mutation_fail.append("the grader accepted an answer with the Antigravity and OpenCode lines swapped")
            swapped_fr = [lines[0], lines[1], lines[3], lines[2]] + lines[4:]
            if grade_one(gold, chr(10).join(swapped_fr))[0]:
                mutation_fail.append("the grader accepted an answer with the OpenCode and OpenCode Free lines swapped")
            dup_badge = list(lines)
            dup_badge[0] = "Claude: ✅ RECOMMENDED AI · " + dup_badge[0][len("Claude:"):].lstrip()
            if grade_one(gold, chr(10).join(dup_badge))[0]:
                mutation_fail.append("the grader accepted an answer with two RECOMMENDED AI badges")
        mutation_fail.extend(selftest_antigravity())
        mutation_fail.extend(selftest_opencode_free())
        # S-B2 (iteration-70; was SX1 iteration-51): D=2 other rows expect Opus low (reject xhigh); knowledge-work D=2 expects high; D=1/D=3 unchanged
        by_id = {e["id"]: e for e in evals}
        for eid in ("b1", "ter1", "m1"):
            g = by_id[eid]
            if grade_one(g, g["golden_output"].replace("effort: low", "effort: xhigh", 1))[0]:
                mutation_fail.append(f"S-B2: {eid} accepted effort: xhigh at D=2")
        for eid, wrong in (("u1", "effort: xhigh"), ("a3", "effort: xhigh"), ("c2", "effort: high")):
            g = by_id[eid]
            if grade_one(g, g["golden_output"].splitlines()[0].replace(g["expected_claude"].split(" · ")[1], wrong, 1) + "\n" + "\n".join(g["golden_output"].splitlines()[1:]))[0]:
                mutation_fail.append(f"S-B2: {eid} accepted {wrong}")
        # OUT1 (iteration-55 / iteration-61): fence tolerance, trailing text, multiple blocks
        if gold:
            g_text = gold["golden_output"].strip()
            if grade_one(gold, g_text + "\nBu görev için Opus 5.5 öneririm.")[0]:
                mutation_fail.append("OUT1: the grader accepted an answer with an appended Turkish sentence")
            if not grade_one(gold, f"```\n{g_text}\n```")[0]:
                mutation_fail.append("OUT1: the grader rejected a fenced golden")
            if not grade_one(gold, f"MODEL: claude-sonnet-5-5\n```text\n{g_text}\n```")[0]:
                mutation_fail.append("OUT1: the grader rejected a fenced golden with MODEL: header and language tag")
            if grade_one(gold, f"```\n{g_text}\n```\nBu görev için Opus 5.5 öneririm.")[0]:
                mutation_fail.append("OUT1: the grader accepted text after the closing fence")
            if grade_one(gold, f"Here you go:\n```\n{g_text}\n```")[0]:
                mutation_fail.append("OUT1: the grader accepted text before the opening fence")
            if grade_one(gold, f"```\n{g_text}\n```\n```\n{g_text}\n```")[0]:
                mutation_fail.append("OUT1: the grader accepted two fenced blocks")
            if grade_one(gold, f"```\n{g_text}")[0]:
                mutation_fail.append("OUT1: the grader accepted an unclosed fence")
        for m in mutation_fail:
            print(f"[FAIL] grader self-test: {m}")
        if not mutation_fail:
            print("[PASS] grader self-test: an answer missing any of the five lines, misordered, carrying two badges, or with trailing text (OUT1) is rejected; Antigravity (AG1) and OpenCode Free (FR2) grammars are enforced")

    passed = sum(1 for r in results if r["passed"] is True)
    failed = sum(1 for r in results if r["passed"] is False)
    missing = sum(1 for r in results if r["passed"] is None)

    for r in results:
        status = {True: "PASS", False: "FAIL", None: "SKIP"}[r["passed"]]
        print(f"[{status}] #{r['id']} {r['eval_name']}: {r['evidence']}")

    print(f"\n{passed}/{len(results)} passed, {failed} failed, {missing} skipped (no output file)")

    if not args.selftest:
        results_dir.mkdir(parents=True, exist_ok=True)
        summary_path = results_dir / "grading.json"
        summary_path.write_text(json.dumps({
            "results": results,
            "summary": {"passed": passed, "failed": failed, "skipped": missing, "total": len(results)},
        }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"Details: {summary_path}")

    sys.exit(1 if (failed > 0 or mutation_fail) else 0)


if __name__ == "__main__":
    main()
