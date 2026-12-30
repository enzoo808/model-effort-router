<div align="center">

<img src="docs/assets/hero.svg" alt="model-effort-router — the best-fit model and effort for your task on Claude, Antigravity, OpenCode Go and OpenCode Free, with one RECOMMENDED AI badge. It routes; it never runs the task." width="100%">

[![checks](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml/badge.svg)](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)](LICENSE)

**[Quick start](#quick-start)** · **[Use](#use)** · **[How it decides](#how-it-decides)** · **[Install](#install)** · **[Checks](#checks)** · **[🇹🇷 Türkçe](README.tr.md)** · **[Website](https://enzoo808.github.io/model-effort-router/)**

</div>

# Paste a task. Get the model and effort to run it on.

`model-effort-router` is a Claude skill that routes a prompt to the best-fit model and effort on four arms — **Claude**, **Antigravity** (Google AI Pro), **OpenCode Go** and **OpenCode Free** — and marks one arm `✅ RECOMMENDED AI`. It only routes; it never runs your task. Say what is too big, what's at stake, and what done looks like; it does the rest.

> **Status (`iteration-80`):** `86` regression evals · `26` OpenCode pool models (`25` rated, `1` unrated: `Qwen3.8 Flash`) · 40-cell CF1 badge share: Claude `14/40` (35%), OpenCode Free `14/40` (35%), Antigravity `10/40` (25%), OpenCode `2/40` (5%). Cold run ×3 (iteration-79 policy; iteration-80 changes no pair, badge or golden): **Opus 5.6 `82/82`**, **Sonnet 5.6 `79/82`** (4 prompts skipped by a safety classifier; `sc1` and `c2` 0/3, `ag5` 1/3 on Sonnet 5.6 — see [`evals/README.md`](evals/README.md), [`CHANGELOG.md`](CHANGELOG.md)).

## Quick start

macOS / Linux, no clone needed:

```bash
mkdir -p ~/.claude/skills/model-secici && curl -fsSL https://github.com/enzoo808/model-effort-router/archive/refs/heads/main.tar.gz \
  | tar -xz --strip-components=2 -C ~/.claude/skills/model-secici model-effort-router-main/skill
```

Windows (PowerShell):

```powershell
git clone https://github.com/enzoo808/model-effort-router.git; cd model-effort-router; powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Then start a **new** Claude Code session and ask:

```text
/model-secici Refactor the payment module across these 40 files to the new idempotency-key API and make the tests pass
```

On **claude.ai**: enable code execution under **Settings → Capabilities** (labeled **Create and edit files** in the updated layout), then upload `model-secici.zip` from [Releases](https://github.com/enzoo808/model-effort-router/releases/latest) (or build it yourself with `powershell -ExecutionPolicy Bypass -File .\build-claude-ai-zip.ps1`) under **Plugins → Add → Upload plugin** (`claude.ai/plugins`; if you still see **Customize**, go to **Customize → Skills → + → Create skill → Upload a skill**). OpenCode needs no separate install (it reads `~/.claude/skills`). Running the skill inside Antigravity is not supported (unverified): Antigravity does not read `~/.claude/skills`, and `SKILL.md` (78 KB, 828 lines) exceeds both its 24,000-byte inlined-body limit and its 800-line / 46,080-byte per-read ceiling (the router still recommends Antigravity models).

## Use

Ask `/model-secici` followed by your task, or ask in plain words which model and effort to use. Prompts can be in any language; the answer is in English. Include size ("40 files", "400 pages"), what done looks like ("make the test suite pass"), and the stakes ("goes to production tonight") — the router scores Risk, Depth, Width and Context from your wording.

One real answer (regression golden `x1`):

```text
/model-secici Find out what three public sources say about the 2026 EU AI Act exemption thresholds for general-purpose models and summarise each source's position side by side
```

```text
Claude: Opus 5.6 · effort: low
Antigravity: Gemini 4 Hydrogen · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 GLM-5.3-Flash · effort: max
OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: max
Evidence: Tie on Omniscience accuracy and Omniscience hallucination (anchors disagree: Omniscience accuracy Claude vs Omniscience hallucination Antigravity): the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives OpenCode Free.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

| Line | Meaning |
|---|---|
| `Claude:` / `Antigravity:` | One model and effort (Antigravity: one Gemini model and picker rung) for that arm. |
| `OpenCode:` | Two Go picks in order — use `#2` if `#1` errors or is overloaded. |
| `OpenCode Free:` | One proven no-training Zen free twin, or why none is usable. |
| `✅ RECOMMENDED AI` | The one arm that fits this task best, compared on independent benchmarks. |
| `Evidence:` | One sentence: the benchmark(s) behind the badge, or the tie and tie-break. |

If the prompt is too ambiguous it answers with a single `Clarify:` line instead. Extra lines (human-review notes, pricing notices, subagent hints) appear only when they apply.

## How it decides

Every task is scored 0–3 on **R**isk (how bad a wrong answer is), **D**epth (how hard the thinking is), **W**idth (how many independent pieces) and **C**ontext (how much has to fit). Inside each arm it picks the lowest-quota model × effort that stays on the task's capability frontier — Claude's 5-hour window and Go's one shared monthly allowance are finite.

The badge is **computed, not guessed**: the four arm lines are compared on the task's own independent benchmarks at the rung each runs (a clean lead needs at least two agreeing anchors; otherwise a fixed order decides, never price). Risk raises human review, not model tier. The router never emits models that train on prompts, says `n/p` instead of guessing, and never interpolates between effort levels.

Full rules: [`skill/SKILL.md`](skill/SKILL.md). Audit data (never loaded to route): [`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md), [`skill/opencode-evidence.json`](skill/opencode-evidence.json), [`skill/reference.md`](skill/reference.md).

## Install

The skill is a folder of text and JSON — no Python, Node or API key needed. `SKILL.md` must sit directly in the folder.

- **Claude Code, every project (recommended):** `./install.sh` (macOS/Linux) or `powershell -ExecutionPolicy Bypass -File .\install.ps1` (Windows) from a clone — copies `skill/` to `~/.claude/skills/model-secici/`. The no-clone one-liners are in [Quick start](#quick-start).
- **Claude Code, one project:** copy `skill/*.md skill/*.json` into `<project>/.claude/skills/model-secici/` and commit it.
- **Claude Code plugin:** `/plugin marketplace add enzoo808/model-effort-router`, then `/plugin install model-secici@model-effort-router` (runs as `/model-secici:model-secici`).
- **claude.ai:** enable code execution under **Settings → Capabilities** (**Create and edit files** in the updated layout), then upload `model-secici.zip` from [Releases](https://github.com/enzoo808/model-effort-router/releases/latest) (build it yourself with `powershell -ExecutionPolicy Bypass -File .\build-claude-ai-zip.ps1`) under **Plugins → Add → Upload plugin** (`claude.ai/plugins`; or **Customize → Skills → + → Create skill → Upload a skill** if you still see **Customize**). No code execution? Use the Turkish plain-text fallback in [`claude-ai/instructions.tr.md`](claude-ai/instructions.tr.md).
- **Acting on the answer in OpenCode:** select `opencode-go/<model-id>` and set the effort with `variant_cycle` (`ctrl+t`) or `#variant`, e.g. `opencode run --model opencode-go/deepseek-v4.1-flash#max "…"`.
- **Update:** repeat the route you used (`git pull` then install again for a clone). **Uninstall:** delete the `model-secici` skill folder. If `/model-secici` is missing, start a new session — skills load at start-up.

## Checks

`evals/routing/evals.json` is a deterministic regression set graded by a regex grader (no LLM in the loop). The same checks run in CI:

```bash
python evals/routing/grade_routing.py --selftest --results-dir /tmp/selftest
python scripts/check_policy_sync.py       # SKILL.md == evals/policy/routing_policy.json
python scripts/check_opencode_pool.py     # pool, rows and badge table vs the evidence
python scripts/check_antigravity.py       # Antigravity arm and badge table, derived
python scripts/check_examples.py          # worked examples agree with their goldens
python scripts/check_mirror_rules.py      # Turkish mirror carries every rule
python scripts/check_local_paths.py       # no home-directory paths in any file
```

On Windows PowerShell, replace `/tmp/selftest` with `$env:TEMP\selftest` (and set `$env:PYTHONUTF8 = "1"` if needed).

Raw cold-run outputs are no longer kept in the tree; [`evals/README.md`](evals/README.md) summarises the latest runs and names the commit that still has them. History: [`CHANGELOG.md`](CHANGELOG.md). License: [MIT](LICENSE).
