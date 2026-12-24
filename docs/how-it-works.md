---
layout: default
title: How it works
description: "How model-effort-router scores a task, checks evidence and decides the RECOMMENDED AI badge — Step 0 to Step 7."
permalink: /how-it-works.html
---

# How it works

The long form of the README: why the router exists, how it treats evidence, and the steps it runs (Step 0 to Step 7). Only [`skill/SKILL.md`](https://github.com/enzoo808/model-effort-router/blob/main/skill/SKILL.md) is read when routing; this page is for auditing.

## Why this exists

The failure mode isn't picking a model that's too weak. It's **reflexively picking
the most expensive model** and burning your quota — Claude's 5-hour window *and* Go's
one shared monthly allowance (each model's limit is a weight on it). Those are the protected resources.

The decision principle, in one sentence:

> **Inside each arm, select the lowest-quota model × effort combination that stays on the
> task-specific capability frontier — and give the badge to the arm whose model
> works best for this prompt (Rule CF1), on the task's own benchmarks, never on quota.**
> The user steers quotas and says when a limit is reached; that arm then leaves the
> comparison.

Not "always cheapest". Not "always strongest". Not "highest benchmark score wins".

```
prompt
  → quality gate                     (Step 0)
  → hard gates: capability/safety/availability/training    (Step 1)
  → task capability profile          (Step 2)
  → R/D/W/C + scope                  (Step 3)
  → candidate model × effort         (Step 4: Claude; Step 4-OC: two OpenCode Go models + FR2 free twin; Step 4-AG: Antigravity)
  → benchmark evidence · comparability · equivalence · dominance (Step 5)
  → capability-first comparison of the four arm lines → ✅ RECOMMENDED AI + Evidence line (Step 6, Rule CF1 + FR2)
  → quota guards + data-policy lines (Step 7)
```

## Data honesty

> **Evidence sets the direction and the equivalence band; the capability profile
> decides which evidence applies; efficiency breaks the ties capability leaves
> open. A leaderboard position on its own decides nothing.**

- **Benchmarks are bound to capabilities.** A pure maths prompt gives Terminal-Bench a weight of zero.
- **Comparability is checked first.** Benchmark, version, harness, tool access, scaffold *and* effort must match.
- **AA rows come from one version image (Intelligence Index v5.1, read 22 Dec 2026; launch-day single source for the 5.6 rows), with Terminal-Bench 4.1 as the terminal anchor.** All v4.3.2 II / TB / USD-per-task figures stay frozen; the two versions are never compared. DeepSeek V4.1 Flash 1214 keeps its 1017 fallbacks on anchors without a 1214 row, labelled per anchor on the [evidence page](https://enzoo808.github.io/model-effort-router/evidence.html).
- **AA Elo intervals decide ties.** A gap inside AA's published Elo interval is not a direction, however large it looks.
  Traps in the record: Z.ai's launch table (vendor-reported, Terminal-Bench 2.1 88.2 — saturated); AA's Coding Agent
  Index is a harness × model aggregate that *contains* Terminal-Bench 4.0, so it is not a second measurement;
  AA prices differ from Go prices (DeepSeek peak/off-peak).
- **No interpolation between effort rungs**, and `n/p` (not published) is an answer.
- **A direction needs two independent measurements that agree (BD1);** a single one decides only at `R=3`.
- **The aggregate index never sets a capability direction** — it only licenses the efficiency tie-break.

The raw evidence is in `../skill/opencode-evidence.json` (machine-readable, what the checks read),
`../skill/opencode-benchmarks.md` (per-model write-up) and `../skill/reference.md` (Claude prices and limits).
The generated [evidence page](https://enzoo808.github.io/model-effort-router/evidence.html) shows per capability row the compared OpenCode models, their VR1 perf/E, the badge cells and each anchor's DeepSeek revision tag (1214 or 1017 fallback).
Only `SKILL.md` is read when routing.


## How it decides

For the result at a glance, see the [routing map](https://enzoo808.github.io/model-effort-router/#routing-map): each task type and depth, the pick on every arm and the badge.

| Step | What happens |
|---|---|
| **0 · Quality gate** | The incoming message is always the prompt to route, never a task to do (Rule IN1). Then four mechanical checks; a choice you openly hand over does not block. If any fires → **no model, no badge, one `Clarify:` line.** |
| **1 · Hard gates** | Claude: sub-second/bulk → Haiku 5.5; offensive security → Opus 4.8; biology → Fable 5.2 (its classifiers can block research tasks; first flag moves the session to Opus 5, later ones are refused); 1000+ files → Opus 5.6 at its D rung. **OpenCode: offensive security / biology / computer-use → `use Claude` (no models); confidential work removes models that train on prompts (no Go paid model trains on prompts since Muse Spark 1.3 Contributor left Go; Go blocks training endpoints by default); image input removes GLM-5.3 (text-only); factual recall removes models with AA-Omniscience v1.1 hallucination > 60% at the emitted rung (Hy4 flash, Hy4, GPT 6 Luna, DeepSeek V4.1 Flash, MiMo-V2.6-Pro); bulk/latency → DeepSeek V4.1 Flash · GPT 6 Luna.** Antigravity: browser work competes for the badge (Rule BR1; personal Google account, current app); desktop control, alone or mixed with a browser, is `— not recommended`. |
| **2 · Capability profile** | One or two tags (`agentic-code`, `deep-reasoning`, `knowledge-work`, `long-context`, `workflow-automation`, …) — what makes benchmark evidence applicable or not. |
| **3 · Score scope & stakes** | **R**isk, **D**epth, **W**idth, **C**ontext — each 0–3. |
| **4 · Candidate model × effort** | Claude: Haiku 5.5 by Rule H1, else model and effort move together with D and the row: `D ≤ 1` Sonnet 5.6 `low`/`medium`; `D = 2` Opus 5.6 `low`; `D = 3` Opus 5.6 `xhigh` on the flagship list, `high` elsewhere; `knowledge-work` / `long-context` stay on Sonnet 5.6 (`high`, then `xhigh`); a `· ultracode` flag on 3+ phases (never a level of its own), `opusplan`. **OpenCode (4-OC): a pair derived by Rule VR1 (share ceiling 2%, E = perf ÷ share_eff, confidential default) — `D ≤ 1` → DeepSeek V4.1 Flash · Muse Ember 1.1; otherwise the capability's VR1 pair, right-column variant at `D = 3` / `R = 3`; effort = the model's own variant: DeepSeek V4.1 Flash / GLM-5.3 / GLM-5.3-Flash / Muse Ember 1.1 `low` at `D ≤ 1`, `max` at `D ≥ 2`; else `default` (MiMo), `xhigh` (Qwen).** Gemini 4 Argon is a GM1-only overlay, never a Step 4-OC pair slot: right-column `#1` on the six GM1 rows and `#2` after a shortfall at `D = 2`. |
| **5 · Evidence, equivalence, efficiency** | Comparability → published dispersion only → dominance (Go cap pressure first for OpenCode). |
| **6 · `✅ RECOMMENDED AI`** | Hard gate → stated limit → MECH1 → applicable capability and its evidence (B1, BD1) read through **CF1: capability first** — the Claude line, the Antigravity line, OpenCode `#1` and `OpenCode Free:` (Rule FR2, picking between the two proven no-training Zen twins `opencode/deepseek-v4.1-flash-free` 200k/32k and `opencode/muse-ember-1.1-free` 1M/270k) are compared at the rung each runs; a clean lead requires perf ≥ 1.05× on ≥ 2 agreeing anchors with none opposing (a single unopposed anchor decides only at `R = 3` with `low-confidence`), otherwise it is a `tie` (fixed order OpenCode Free, OpenCode, Antigravity, Claude; `Evidence:` names any single-anchor leader in ≤ 12 words). One badge, one `Evidence:` sentence, and all five lines always print. |
| **7 · Quota guards** | `R=3` → human-review note. Escalation is a model change. DeepSeek paid peak-hours (Rule 10), Gemini (Rule 11) and the compact `Free lane:` limited-time notice (Rule 17; Rule 16 withdrawn) are auto-added. |

Muse Ember 1.1 is verified working from Türkiye (Meta's Geographic Use Policy note stays).
Two design choices carried over: **risk raises human oversight, not model tier**, and
**when in doubt, round down**.

