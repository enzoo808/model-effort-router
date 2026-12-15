---
title: "model-effort-router"
description: "Which Claude model and effort, which Gemini 4 model in Antigravity, and which OpenCode Go models to use — routed from your task, never run."
layout: page
---

**Which Claude model and effort should I use?** **Sonnet vs Opus effort**, the **OpenCode Go model choice**, and **Gemini 4 Neon / Carbon / Hydrogen in Antigravity** all get one answer: `model-effort-router` scores your task, checks it against independent benchmarks, and replies in four lines — a Claude model and effort, one Antigravity Gemini model and rung, two ordered OpenCode Go picks, and one `Evidence:` sentence. It is a [Claude skill](https://docs.claude.com/en/docs/claude-code/skills) that never runs your task; it only routes it. Its output is English, and it routes prompts written in any language. Picking the biggest model by reflex burns what actually runs out — **Claude's 5-hour window** and **OpenCode Go's one shared monthly allowance** — so it picks the best-fit model for this prompt on each arm, compared on independent benchmarks; inside each arm, the lowest-quota model × effort that clears the bar.

## Install

**Claude Code** — no clone needed:

```bash
mkdir -p ~/.claude/skills/model-secici && curl -fsSL https://github.com/enzoo808/model-effort-router/archive/refs/heads/main.tar.gz \
  | tar -xz --strip-components=2 -C ~/.claude/skills/model-secici model-effort-router-main/skill
```

Then start a new Claude Code session and type `/model-secici` followed by your task. Windows, clone, per-project and plugin routes are in the [full install section](https://github.com/enzoo808/model-effort-router#-install).

**claude.ai** — turn on **code execution**, open **Settings → Features → Custom Skills**, and upload the latest `model-secici.zip` from the [releases page](https://github.com/enzoo808/model-effort-router/releases/latest).

## FAQ

### What is model-effort-router?
`model-effort-router` is a Claude skill that scores a task, checks independent benchmarks, and returns one Claude model × effort (plus optional `· subagents: Haiku 5.5 medium` for `R ≤ 2` read-only exploration), one Antigravity Gemini 4 model and rung (plus optional `· Orchestrator: planner Neon high, executor Hydrogen high` on `opusplan`), and two ordered OpenCode Go picks — then marks one ecosystem ✅ RECOMMENDED AI. It never runs the task. Start with [What you get](https://github.com/enzoo808/model-effort-router#-what-you-get) and [Reading the answer](https://github.com/enzoo808/model-effort-router#-reading-the-answer).

### How do I install it in Claude Code or claude.ai?
Claude Code: run the one-liner above, or clone the repo and run `./install.sh` (`install.ps1` on Windows). claude.ai: turn on code execution, then upload the latest `model-secici.zip` under Settings → Custom Skills. Both routes, with a verify step, are in [Install](https://github.com/enzoo808/model-effort-router#-install).

### Does it run my task?
No. It only routes: it prints the model and effort to use, and you run the task yourself in Claude, Antigravity or OpenCode. See [Reading the answer](https://github.com/enzoo808/model-effort-router#-reading-the-answer).

### Does it need an API key?
No. The skill is a folder of text and JSON files — no Python, Node or API key. An OpenCode Go plan is optional and only needed if you want to act on the `OpenCode:` line; see [Before you start](https://github.com/enzoo808/model-effort-router#before-you-start).

### How is the ✅ RECOMMENDED AI badge decided?
Rule CF1 compares the Claude line, the Antigravity line and OpenCode `#1` on the task's own anchors at the rung each line runs. A clean lead needs performance ≥ 1.05× every rival on at least two agreeing anchors with none opposing; anything else is a tie that goes OpenCode, then Antigravity, then Claude — except at `D = 3` Rule TL1 bars any rated arm with `perf < best / 1.5` from taking a tie or fixed-order badge — see [How it decides](how-it-works.html).

### Which models does it cover?
Six Claude models (Haiku 5.5, Sonnet 5.5, Opus 5.5, Opus 4.8, Fable 5.2, Mythos 5.2), 23 rated OpenCode Go models in tiers, and Gemini 4 Neon / Carbon / Hydrogen on Antigravity. The full list is in [The model pool](https://github.com/enzoo808/model-effort-router#-the-model-pool).

### How does it protect the Claude 5-hour window and the OpenCode Go allowance?
It picks the best-fit model for this prompt on each arm, compared on independent benchmarks; inside each arm it starts from the lowest-quota model × effort that stays on the task's capability frontier, and keeps premium models as escalation only. Go's paid models share one allowance, so switching models does not refill it; say a limit is reached and that arm leaves the comparison. See [What you get](https://github.com/enzoo808/model-effort-router#-what-you-get) and [Writing a good prompt](https://github.com/enzoo808/model-effort-router#writing-a-good-prompt).

### My chat adds its own recommendation after the router's answer. What do I do?
The badge is the router's recommendation, and chat models sometimes add a comment of their own. Add this sentence to your claude.ai **Settings → Preferences** (or Project instructions): *"After a model-secici answer, add no comment, advice or summary; reply with the code block only and never recommend a different model."* If a contradiction repeats, report it as an issue with a screenshot.

### Does it recommend subagents or the Orchestrator?
Yes, as optional quota/mechanism suffixes inside the existing lines — never as a quality claim, because no independent measurement of main-plus-cheaper-subagent or Orchestrator pairs exists. When Claude is Sonnet 5.5 or Opus 5.5 (`D >= 2`, `R <= 2`, `W >= 2`, `C >= 2`) on `agentic-code`, `long-context` or `research-synthesis` with a read-only exploration phase, it appends ` · subagents: Haiku 5.5 medium` and an auto `Subagents:` line advising per-call `model: haiku` instead of `CLAUDE_CODE_SUBAGENT_MODEL` (edits, diagnosis, verification and judgement stay on the main model). When a task routes to `opusplan`, the Antigravity line appends ` · Orchestrator: planner Neon high, executor Hydrogen high` (documented single-agent handoff defaults in Settings > Models > Orchestrator, not parallel) without changing the AG2 model or rung. Rule SUB4 bars both suffixes from affecting CF1 perf, ties, the badge or `Evidence:`, and Opus-plus-Sonnet fan-out (`SUB2`) remains parked until independent benchmarks exist.

### How current is the benchmark data?
The routing policy is **iteration-59** (15 Dec 2026), and the AA Intelligence Index column is **v5.0.2** (24 Nov 2026, read 1 Dec 2026); prices, caps and retention terms are dated per row. See [Built on evidence, not vibes](https://github.com/enzoo808/model-effort-router#-built-on-evidence-not-vibes).

## Links

- [Full README](https://github.com/enzoo808/model-effort-router) — install, worked examples, model pool, validation.
- [How it works](how-it-works.html) — Step 0 to Step 7, hard gates, R/D/W/C scoring and Rule CF1.
- [Changelog](https://github.com/enzoo808/model-effort-router/blob/main/CHANGELOG.md) — every routing-policy iteration.
- [Benchmarks](https://github.com/enzoo808/model-effort-router/blob/main/skill/opencode-benchmarks.md) — OpenCode evidence per model, with sources.
- [Evidence JSON](https://github.com/enzoo808/model-effort-router/blob/main/skill/opencode-evidence.json) — machine-readable rows the checks derive from.
- [Turkish README](https://github.com/enzoo808/model-effort-router/blob/main/README.tr.md) — Türkçe.
- [License](https://github.com/enzoo808/model-effort-router/blob/main/LICENSE) — MIT.
