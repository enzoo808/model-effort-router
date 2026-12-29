<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero.svg">
  <img src="docs/assets/hero-light.svg" alt="model-effort-router — best-fit model and effort on Claude, Antigravity, OpenCode Go and OpenCode Free, with one RECOMMENDED AI badge. It routes; it doesn't run." width="100%">
</picture>

<br>

[![checks](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml/badge.svg)](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)](LICENSE)
[![Claude Code skill](https://img.shields.io/badge/Claude_Code-skill-d2a8ff?style=flat-square)](#install)
[![claude.ai](https://img.shields.io/badge/claude.ai-custom_skill-58a6ff?style=flat-square)](#install)
[![OpenCode Go](https://img.shields.io/badge/OpenCode-Go-3fb950?style=flat-square)](#install)
[![Policy](https://img.shields.io/badge/policy-iteration--78-8b949e?style=flat-square)](CHANGELOG.md)
[![Regression evals](https://img.shields.io/badge/regression_evals-86-8b949e?style=flat-square)](#validation)

**[Quick start](#quick-start)** · **[Install](#install)** · **[Reading the answer](#reading-the-answer)** · **[How it decides](#how-it-decides)** · **[Examples](#examples)** · **[Gallery](https://enzoo808.github.io/model-effort-router/gallery.html)** · **[Evidence](#evidence-you-can-check)** · **[Reliability](https://enzoo808.github.io/model-effort-router/#reliability)** · **[Evidence page](https://enzoo808.github.io/model-effort-router/evidence.html)** · **[FAQ](#faq)** · **[Changelog](CHANGELOG.md)** · **[🇹🇷 Türkçe](README.tr.md)**

</div>

# Paste a task. Get the model and effort to run it on.

For **Claude**, **Antigravity** (Google AI Pro, when allowed), your **OpenCode Go** plan *and* **OpenCode Free** (Zen) — plus which to use. It never runs the task; it only routes it.

`model-effort-router` is a Claude skill that scores your task, checks it against independent benchmarks, and replies in five lines: a Claude model and effort, one Antigravity Gemini 4 model and rung, two ordered OpenCode Go picks, one `OpenCode Free:` pick (proven no-training Zen free twin, Rule FR2), and one `Evidence:` sentence — plus exactly one `✅ RECOMMENDED AI` badge for the line that works best for *this* prompt. Picking the biggest model by reflex burns what actually runs out — **Claude's 5-hour window** and **OpenCode Go's one shared monthly allowance** — so inside each arm it picks the lowest-quota model × effort that stays on the task's capability frontier. Its output is English and it routes prompts in any language.

## Quick start

**macOS / Linux — no clone needed** (installs into `~/.claude/skills/model-secici`):

```bash
mkdir -p ~/.claude/skills/model-secici && curl -fsSL https://github.com/enzoo808/model-effort-router/archive/refs/heads/main.tar.gz \
  | tar -xz --strip-components=2 -C ~/.claude/skills/model-secici model-effort-router-main/skill
```

**Windows (PowerShell):**

```powershell
git clone https://github.com/enzoo808/model-effort-router.git; cd model-effort-router; powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Then open a **new** Claude Code session and ask:

```text
/model-secici  Refactor the payment module across these 40 files to the new idempotency-key API and make the tests pass
```

**claude.ai:** turn on **code execution**, then upload the latest `model-secici.zip` from the [releases page](https://github.com/enzoo808/model-effort-router/releases/latest) under **Settings → Features → Custom Skills**. Antigravity and OpenCode need no separate install. More routes (one project, plugin, OpenCode Go, update/uninstall) are in [Install](#install).

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/steps.svg">
  <img src="docs/assets/steps-light.svg" alt="Three steps: install in Claude Code with ./install.sh or .\install.ps1, or turn on code execution in claude.ai and upload model-secici.zip under Settings → Features → Custom Skills; then start a new session and ask /model-secici followed by your task." width="860">
</picture>

</div>

## What you get

| Claude | Antigravity | OpenCode Go &amp; Free |
|---|---|---|
| **One model × effort** inside the Claude 5-hour window. Haiku 5.5, Sonnet 5.6, Opus 5.6, Opus 4.8, Fable 5.2, Mythos 5.2. Adds `· subagents: Haiku 5.5 medium` on qualifying read-only exploration tasks (Rule SUB1). | **One Gemini 4 model and picker rung** (Neon, Carbon, Hydrogen or Helium); the arm's best pick, always. Adds `· Orchestrator: planner Neon high, executor Helium high` on `opusplan` tasks and on Carbon/Neon lines without `— not recommended` (Rule SUB3). Gates end the line `— not recommended: <reason>`. | **Two ordered Go picks** `#1` and `#2` (shared allowance; premium models are escalation only) plus one `OpenCode Free:` Zen twin (Rule FR2), each with an effort OpenCode actually offers. Use `#2` if `#1` errors or is overloaded. |

**The badge is computed, not guessed.** The Claude line, the Antigravity line, OpenCode `#1` and OpenCode Free (`FR`, Rule FR2) are compared on the task's own benchmarks at the rung each runs (Rule CF1): a clean lead needs performance ≥ 1.05× every rival on at least two agreeing anchors with none opposing; a single unopposed anchor decides only at `R = 3` (`low-confidence`); any other tie goes by the fixed order OpenCode Free, OpenCode, Antigravity, Claude — never by price. **No prompt training by default**: the router never emits models that train on prompts (Go blocks training endpoints by default; both FR2 free twins — `opencode/deepseek-v4.1-flash-free` and `opencode/muse-ember-1.1-free` — are documented as not trained on) and keeps the Antigravity data-use opt-out note. **Risk raises human oversight, not model tier.** No API key, no Python or Node — the skill is a folder of text and JSON files.

<details>
<summary><b>How it differs from a typical "model picker"</b></summary>
<br>

| | Typical "model picker" | **model-effort-router** |
|---|---|---|
| **Scope** | One vendor, a model name | **Four arm lines** (Claude, Antigravity, OpenCode Go, OpenCode Free), model **and effort level**, side by side |
| **Output** | "Use the strongest model" | Claude pick + Antigravity pick + two ordered OpenCode Go picks + OpenCode Free twin + **one** recommendation |
| **Basis** | Vibes, leaderboard rank | **Task-bound evidence**, comparability checked first |
| **Cost model** | "Cheaper is better" | The 5-hour window and **Go's shared allowance** |
| **Risk** | Bigger model for scarier work | **Risk raises human oversight, not model tier** — you get a review note, not a pricier model |
| **Privacy** | Not considered | **Never emits models that train on prompts** (Go blocks training endpoints by default; Antigravity keeps its data-use opt-out note) |
| **Honesty** | Always sounds sure | Flags `low-confidence` rows, says `n/p` (not published) instead of guessing, never interpolates between effort rungs |

</details>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/demo.svg">
  <img src="docs/assets/demo-light.svg" alt="Two real golden answers: eval x1 gives the RECOMMENDED AI badge to OpenCode Free (Muse Ember 1.1 Free max); eval p1 gives the badge to Claude (Opus 5.6 low) after an OpenCode attempt fell short; both print all five lines plus their automatic Free lane line." width="860">
</picture>

</div>

## How it decides

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/how-badge-decided.svg">
  <img src="docs/assets/how-badge-decided-light.svg" alt="Flow diagram: your task → score R, D, W, C each 0–3 → four arm lines (Claude, Antigravity, OpenCode, OpenCode Free) → Rule CF1 compares the four arm lines on the task's own anchors (clean lead ≥ 1.05× on at least two agreeing anchors, single anchor only at R = 3, else tie by fixed order OpenCode Free, OpenCode, Antigravity, Claude; TL1 bars D = 3 arms below best / 1.5) → badge or tie → Rule OUT1: one answer block only, five lines, one badge, extras only when they apply, nothing before or after." width="100%">
</picture>

Every task is scored on four axes, each 0–3:

| Axis | Question it answers | What it drives |
|---|---|---|
| **R** — Risk | How bad is a wrong answer? | Human-review note (never a bigger model) |
| **D** — Depth | How hard is the thinking? | Model tier and effort level |
| **W** — Width | How many independent pieces or phases? | `ultracode` workflow flag, `opusplan` |
| **C** — Context | How much has to fit? | Models that can hold it |

The decision principle, in one sentence:

> **Pick the best-fit model × effort for this prompt on each arm, compared on independent benchmarks; inside each arm, select the lowest-quota combination that stays on the task-specific capability frontier.** Prefer the stronger candidate when the task-relevant difference is meaningful; prefer the more quota-efficient one when capability sits inside a defensible equivalence band.

- **Rule CF1 (capability-first badge):** clean lead = performance ≥ 1.05× every rival on ≥ 2 agreeing anchors rating both models, none opposing; otherwise a tie (fixed order OpenCode Free, OpenCode, Antigravity, Claude). A single unopposed anchor decides only at `R = 3` (`low-confidence`, `†`).
- **Rule FR2 (OpenCode Free fifth line):** compares the two proven no-training Zen twins (`DeepSeek V4.1 Flash 1214 Free` 200k/32k, `Muse Ember 1.1 Free` 1M/270k) by VR1 perf/coverage with share ignored (ties < 1.5 → wider limits, Ember); enters CF1 as a fourth candidate (`FR`).
- **Rule TL1 (trail guard):** at `D = 3` (any `R`), a rated candidate with `perf < best / 1.5` cannot take the badge through the fixed order or a single-anchor tie.
- **Rule OUT1 (answer block only):** reply with the answer lines in **one** code block and nothing before or after it — no advice, second recommendation, translation, summary or question.
- **Stated limits:** say "my Antigravity quota is used up" (or Claude, or Go) and that arm leaves the comparison; a stated Go limit drops only paid `OpenCode` (zero-allowance `OpenCode Free` stays).
- **Subagent / Orchestrator hints** (`· subagents: …`, `· Orchestrator: …`) are optional suffixes; Rule SUB4 bars them from affecting perf, ties, the badge or `Evidence:`.

The [routing map](https://enzoo808.github.io/model-effort-router/#routing-map) shows the usual pick on every arm, and who holds the badge, for each task type and depth.

Step-by-step detail, with every gate and rule — Step 0 to Step 7: **[docs/how-it-works.md](docs/how-it-works.md)** (or the [Pages version](https://enzoo808.github.io/model-effort-router/how-it-works.html)).

## Reading the answer

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/answer-anatomy.svg">
  <img src="docs/assets/answer-anatomy-light.svg" alt="Anatomy of a router answer using the lc1 golden: Claude line with optional subagents suffix, Antigravity line, OpenCode line, OpenCode Free line with the RECOMMENDED AI badge (Muse Ember 1.1 Free max because 700 pages > 200k), Evidence line, and extras lines for DeepSeek peak-hours pricing, Free lane offer notice and Subagents." width="100%">
</picture>

```text
Claude:        ✅ RECOMMENDED AI · Opus 5.6 · effort: low · subagents: Haiku 5.5 medium
Antigravity:   Gemini Helium · effort: high
OpenCode:      #1 Muse Ember 1.1 · effort: max · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence:      Claude leads on TB 4.1 and FrontierCode-AA 2.0 (the Claude line), on agreeing anchors.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

| Line | What it tells you |
|---|---|
| `Claude:` | The one Claude model and effort to use if you pick Claude — plus `· subagents: Haiku 5.5 medium` under Rule SUB1 when the prompt asks for a read-only stage (`Sonnet 5.6`/`Opus 5.6`, `D ≥ 2`, `R ≤ 2`, `W ≥ 2`, `C ≥ 2`). |
| `Antigravity:` | One Gemini 4 model and picker rung (`Neon` / `Carbon` / `Hydrogen` / `Helium`), always — it only recommends, so the line never reads as if the prompt cannot run there. Appends `· Orchestrator: planner Neon high, executor Helium high` on `opusplan` tasks and whenever it names Gemini 4 Carbon or Neon without `— not recommended` (Rule SUB3; Hydrogen/TG1 lines get none). A gate adds `— not recommended: <reason>` and bars the badge; only Claude-only tools (TG1) print `use Claude`. Browser work is recommendable (Rule BR1: personal Google account, current app); desktop control is not. Shipped with `AG-OPT: confirmed`. |
| `OpenCode:` | **Two** Go models in order — `#1` the pick, `#2` the runner-up — each with the effort OpenCode actually offers (`low` / `high` / `max`, `xhigh`, or `default`). |
| `OpenCode Free:` | **One** proven no-training Zen free twin (`DeepSeek V4.1 Flash 1214 Free` or `Muse Ember 1.1 Free`) with its effort (`low` at `D ≤ 1`, `max` at `D ≥ 2`) — or `none usable — <reason>` / `use Claude — same gate` (Rule FR2). Can take the badge when usable. |
| `✅ RECOMMENDED AI` | The ecosystem whose model works best for this prompt (Rule CF1). Exactly one badge; **every answer prints all five lines, then stops** (Rule OUT1). |
| `Evidence:` | One sentence naming the leading arm and benchmark(s), or the tie and fixed order. `low-confidence` = `R = 3` single unopposed anchor; `tie` = within 5%, unrated, or single-anchor/disagreeing at `R ≤ 2` (Rule TL1 filters at `D = 3` by `best / 1.5`; names any single-anchor leader in ≤ 12 words). |
| *Extra lines* | Added only when they matter: a human-review note at high risk, DeepSeek's peak-hours pricing, `Free lane:` limited-time notice, `/fast` availability, an `Ultracode:` or `Subagents:` hint, the `Antigravity browser:` account condition, data-policy warnings. |
| `Clarify:` | Instead of everything above, when the prompt is too ambiguous to route. |

> **If the Claude line ends in `· ultracode`**, the router adds an `Ultracode:` line. Start the prompt you then run in Claude Code with `ultracode:` to run *only that task* as a workflow; `/effort ultracode` would keep it on for the whole session and spend your limits faster. It appears only on jobs over 30 minutes where 100+ units each need judgement, or where three workloads feed each other.

**Writing a good prompt:** the router scores **R**isk, **D**epth, **W**idth and **C**ontext from your wording, so say **what and how big** ("40 files", "400 pages"), **what done looks like** ("make the test suite pass"), and **the stakes** ("goes to prod tonight"). Words that change the answer: *"this is non-confidential"* unlocks Antigravity data use (Rule NC1; never assumed from tone; no Go paid model trains on prompts); *"an earlier OpenCode attempt fell short"* escalates `#2` to a premium OpenCode model (or Gemini 4 Argon on GM1 rows); *"my Go allowance is used up"* names what still helps (a Zen free twin, Extra Usage, or the Claude line).

<details>
<summary><b>Optional suffixes and extras in detail</b></summary>
<br>

- **`· subagents: Haiku 5.5 medium`** — appended to the Claude line for `Sonnet 5.6`/`Opus 5.6` tasks at `D ≥ 2, R ≤ 2, W ≥ 2, C ≥ 2` on `agentic-code` / `long-context` / `research-synthesis` when the prompt itself asks for a read-only stage, with an auto `Subagents:` line advising per-call `model: haiku` instead of `CLAUDE_CODE_SUBAGENT_MODEL`. Edits, diagnosis, verification and judgement stay on the main model. A quota choice, not a quality claim.
- **`· Orchestrator: planner Neon high, executor Helium high`** — appended to the Antigravity line on `opusplan` tasks and whenever it names Gemini 4 Carbon or Neon without `— not recommended` (AG2 model and rung unchanged; Hydrogen/TG1 lines get none). Documented single-agent handoff defaults in Settings → Models → Orchestrator, not parallel; a larger planner with a faster executor, vendor statement only.
- **Rule SUB4** bars both suffixes from changing CF1 perf, ties, the badge or `Evidence:`; Opus-plus-Sonnet fan-out (`SUB2`) remains parked until independent benchmarks exist.

</details>

## Examples

Five real goldens from `evals/routing/evals.json`, text verbatim. Output is English; prompts can be any language. Browse all 86 goldens in the [example gallery](https://enzoo808.github.io/model-effort-router/gallery.html).

<details>
<summary><b>eval x1 — tie on Omniscience; badge goes to OpenCode Free</b></summary>
<br>

**Prompt:** Find out what three public sources say about the 2026 EU AI Act exemption thresholds for general-purpose models and summarise each source's position side by side

```text
Claude: Opus 5.6 · effort: low
Antigravity: Gemini 4 Hydrogen · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 GLM-5.3-Flash · effort: max
OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: max
Evidence: Tie on Omniscience accuracy and Omniscience hallucination (anchors disagree: Omniscience accuracy Claude vs Omniscience hallucination Antigravity): the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives OpenCode Free.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

</details>

<details>
<summary><b>eval p1 — an earlier OpenCode attempt fell short; the badge goes to Claude</b></summary>
<br>

**Prompt:** The first OpenCode attempt at migrating these 30 files from the logging API v1 to v2 fell short — the v2 API changes error and async semantics so each caller needs a judgement call — redo it and make the test suite pass

```text
Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: low
Antigravity: Gemini Helium · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 Gemini 4 Argon · effort: high
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence: The OpenCode attempt fell short, so #2 escalates to Gemini 4 Argon (about 8.3% of the monthly allowance) and OpenCode Free cannot take the badge; Claude Opus 5.6 low leads Helium high on Terminal-Bench 4.1 and FrontierCode-AA 2.0, so Claude takes the badge.
Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on; limit USD 15 (Go console, 3 Dec 2026); if it errors or is overloaded, run the row's other model.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

</details>

<details>
<summary><b>eval c1 — three phases that feed each other; Claude wins on the <code>ultracode</code> mechanism</b></summary>
<br>

**Prompt:** Stand up the new staging environment from scratch: Terraform it, deploy the 12 services, seed the data, run the smoke suite, and fix whatever does not come up.

```text
Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: high · ultracode
Antigravity: Gemini Helium · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence: Three phases that feed each other (O=high): MECH1 decides for Claude, since ultracode has no counterpart on Antigravity or OpenCode and the terminal-tool row carries no clean direction.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
Ultracode: start the prompt with "ultracode:" to run only this task as a workflow — /effort ultracode (v2.1.284+) stays on for the whole session and spends your limits faster. Set the effort above separately; ultracode no longer changes it.
```

</details>

<details>
<summary><b>eval sub1 — read-only exploration adds the <code>subagents:</code> suffix and <code>Subagents:</code> line</b></summary>
<br>

**Prompt:** Across our 35-service monorepo (medium codebase, ~150k tokens), find and map every endpoint still reading the legacy session header, then migrate those 25 handlers to the new auth middleware and make the test suite pass.

```text
Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: low · subagents: Haiku 5.5 medium
Antigravity: Gemini Helium · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence: Claude leads on TB 4.1 and FrontierCode-AA 2.0 (the Claude line), on agreeing anchors.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
Subagents: ask for Haiku 5.5 subagents for the read-only search (model: haiku per call); do not set CLAUDE_CODE_SUBAGENT_MODEL (forces custom subagents, edits included; not Explore). A quota choice, not a quality claim.
```

</details>

<details>
<summary><b>eval sub3 — <code>opusplan</code> adds the <code>Orchestrator:</code> suffix to the Antigravity line</b></summary>
<br>

**Prompt:** Design from scratch a new event-sourced ledger architecture for our 40 financial microservices — the hard part is settling the event schema, idempotency guarantees and snapshot-compaction invariants; once designed, rolling the adapter out across the 40 services is the same mechanical boilerplate repeated service by service behind a feature flag.

```text
Claude: ✅ RECOMMENDED AI · opusplan · plan: xhigh · execute: medium
⚠️ Effort does not carry over — after switching to execution mode set it manually with /effort medium.
Antigravity: Gemini 4 Carbon · effort: high · Orchestrator: planner Neon high, executor Helium high
OpenCode: #1 Gemini 4 Argon · effort: high · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence: opusplan is a mechanism the other arms lack (MECH1) and deep-reasoning at D=3 ties within 1.05, so Claude holds the badge.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on; limit USD 15 (Go console, 3 Dec 2026); if it errors or is overloaded, run the row's other model.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

</details>

## Install

The skill needs no Python, no Node and no API key — it is a folder of text and JSON files.

<details open>
<summary><b>Claude Code — every project</b> (recommended)</summary>
<br>

Installs at user scope, so `/model-secici` works in every project on this machine.

```bash
git clone https://github.com/enzoo808/model-effort-router.git
cd model-effort-router
./install.sh                # macOS / Linux
```

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1   # Windows (PowerShell)
```

Both scripts copy `skill/` into `~/.claude/skills/model-secici/` (Windows: `%USERPROFILE%\.claude\skills\model-secici\`). Or do it by hand:

```bash
mkdir -p ~/.claude/skills/model-secici
cp skill/*.md skill/*.json ~/.claude/skills/model-secici/
ls ~/.claude/skills/model-secici
# SKILL.md  opencode-benchmarks.md  opencode-evidence.json  reference.md
```

`SKILL.md` must sit directly in the folder, not in a sub-folder. Then start a **new** Claude Code session and run `/model-secici <your task>`. It also fires on plain questions like *"which model should I use for this?"*

</details>

<details>
<summary><b>Claude Code — one project / your team</b></summary>
<br>

Put the skill inside the repository so everyone who clones it gets it:

```bash
mkdir -p .claude/skills/model-secici
cp /path/to/model-effort-router/skill/*.md /path/to/model-effort-router/skill/*.json .claude/skills/model-secici/
git add .claude/skills/model-secici && git commit -m "Add model-secici skill"
```

</details>

<details>
<summary><b>claude.ai / Claude Desktop</b> (native custom skill)</summary>
<br>

1. Download `model-secici.zip` from the [latest release](https://github.com/enzoo808/model-effort-router/releases/latest), or build it with `.\build-claude-ai-zip.ps1` (the zip is generated at release time, not committed).
2. Open **claude.ai → Settings → Features** and make sure **code execution** is on.
3. Under **Custom Skills**, choose **Upload** and select the zip.
4. In a chat, ask *"which model should I use for: …"* followed by your task.

No code execution on your plan? Use the plain-text fallback in [`claude-ai/instructions.tr.md`](claude-ai/instructions.tr.md) (Turkish).

</details>

<details>
<summary><b>OpenCode Go</b> — acting on the answer</summary>
<br>

OpenCode has no skill mechanism: take `#1` from the `OpenCode:` line and apply it.

1. In OpenCode select the model as **`opencode-go/<model-id>`**.
2. Set the effort with **`variant_cycle`** (`ctrl+t`) until it shows the effort the router named — or pick it directly with `#variant`: `opencode run --model opencode-go/deepseek-v4.1-flash#high "…"` (the same `provider/model#variant` form works in agent and command `model` fields; the root `model` setting keeps no variant). MiMo-V2.6 exposes no variants (thinking is always on), so the router writes `default`.
3. If `#1` errors or is overloaded, use `#2`. If Go says a limit is reached, or the result falls short, tell the router: every paid Go model draws on the same allowance, so it names what still helps (a Zen free twin, Extra Usage, or Claude); a shortfall escalates.

</details>

<details>
<summary><b>Claude Code — as a plugin (marketplace)</b></summary>
<br>

```text
/plugin marketplace add enzoo808/model-effort-router
/plugin install model-secici@model-effort-router
```

Plugin skills are namespaced under the plugin name; after install, the skill runs as `/model-secici:model-secici` in a new session.

</details>

<details>
<summary><b>Update · uninstall · troubleshooting</b></summary>
<br>

**Update** — repeat the route you used. Installed from a clone? `cd model-effort-router && git pull && ./install.sh` (Windows: `git pull`, then `powershell -ExecutionPolicy Bypass -File .\install.ps1`).
**Uninstall** — `rm -rf ~/.claude/skills/model-secici` (Windows: delete `%USERPROFILE%\.claude\skills\model-secici`).

| Symptom | Fix |
|---|---|
| `/model-secici` isn't listed | Start a **new** session — skills load at start-up. Check `~/.claude/skills/model-secici/SKILL.md` exists (not `.../model-secici/skill/SKILL.md`). |
| The one-liner extracts nothing | `curl` and `tar` must be on your `PATH`; on Windows use the PowerShell line or the zip. |
| `install.ps1` fails with "running scripts is disabled" | Run it with the bypass flag: `powershell -ExecutionPolicy Bypass -File .\install.ps1` |
| claude.ai rejects the upload as "invalid characters" | Build the zip with `build-claude-ai-zip.ps1`, which writes forward slashes. |
| It only prints a `Clarify:` line | Working as designed: the prompt was ambiguous. Answer the question and ask again. |
| It doesn't fire on a plain question | Use the explicit `/model-secici …` command. |

</details>

## The model pool

**Claude arm** — one model and one effort, picked by depth and context:

| Model | Role |
|---|---|
| **Haiku 5.5** | The light-quota pick for small, shallow work (`D ≤ 1` reading and transform tasks) |
| **Sonnet 5.6** | Daily work (`D ≤ 1`), and `knowledge-work` / `long-context` at every depth |
| **Opus 5.6** | Flagship: every other row from `D = 2` up, and the 1000+ files gate |
| **Opus 4.8** | Legacy — kept only for the offensive-security gate (fast mode removed 30 Nov 2026) |
| **Fable 5.2** | Biology-adjacent R&D, and the last escalation after an Opus `max` shortfall on `deep-reasoning` / `science` (`/fast` available) |
| **Mythos 5.2** | Fable 5.2 with permissive safeguards — Life Sciences Verification Program only |

**OpenCode Go arm** — the **25 rated models**, in tiers. Go's paid models share **one** allowance, counted over 5-hour, weekly and monthly windows; each model's monthly limit is its weight on it, so what matters is how many *real* agent tasks the allowance buys on that model (Go Plus, USD 40, raises each limit 2–4×). Tier membership is **by data** (Rule VR1: share = `100 ÷ tasks_mo` at or below the 2% ceiling); the task counts below are from the 15 Dec 2026 HF snapshot plus 12 Dec Arena pages (Step 5 Preview proxy, Hy4 flash, DeepSeek 1214 p50 USD 0.15):

| Tier | Models | Role |
|---|---|---|
| **Routable** — the default pairs | Hy4 flash 3333 · Muse Ember 1.1 2000 · MiMo-V2.6-Flash 857 · DeepSeek V4.1 Flash 667 · GLM-5.3-Flash 316 · GLM-5.3 159 · GPT 6 Luna 150 · Hy4 105 · MiMo-V2.6-Pro 88 | 88–3,333 tasks a month on the allowance (share at or below the 2% ceiling — VR1; Muse Ember 1.1 is verified working from Türkiye and still region-limited by Meta's Geographic Use Policy, Zen free twin `opencode/muse-ember-1.1-free` 1M / 270k; Rule 15 `mimo-v2.6-flash-free` withdrawn) |
| **Premium** — escalation only | Qwen4 Max 8 · Qwen3.8 Max 9 · Kimi K3 11 · Grok 4.7 4 · Kimi K3.1 Pro 40 · GLM-5.4 15 · MiniMax M4 23 · Step 5 19 | 4–40 tasks a month (above the VR1 ceiling — Kimi K3.1 Pro 2.5%, Step 5 5.27% on the old Preview proxy); never in a routed pair, only as `#2` after a stated shortfall |
| **Gemini (GM1)** — overlay (GM1-only, never a VR1 pair slot) | Gemini 4 Argon | Go's plain `gemini-4-argon` (not trained on — docs/go), open by default: `#1` at `D = 3` / `R = 3` on six rows and `#2` after a shortfall at `D = 2`, never at `D ≤ 2` with `R ≤ 2`; USD 15 limit (about 12 tasks/month, ~8.3% share; Google deprecated `gemini-4-argon` 15 Dec — Go equivalence unverified) |
| **Unrated** — never selected | Qwen3.8 Flash | Every row under that name is "Qwen3.8-Flash-Next", a different open-weights model; `n/p` |
| **Dominated** | DeepSeek V4 Pro · MiniMax M3 · Kimi K2.7 Code · Qwen3.7 Plus · Claude Haiku 5.5 · Gemini 3.8 Flash | Rated and tracked; no row ever emits them |

> Effort is the variant OpenCode *actually offers for that model* (`low` / `high` / `max`, `xhigh`, or `default`), never a value it would reject. DeepSeek V4.1 Flash, GLM-5.3, GLM-5.3-Flash and Muse Ember 1.1 write `D ≤ 1` `low` and `D ≥ 2` `max` (DeepSeek `high` is offered but never emitted). DeepSeek's cap is USD 100 (Go's page also says to select **Global** under Settings → Privacy → Regions for DeepSeek; the default regions are Europe & United States). Go and Zen's free twin (`DeepSeek V4.1 Flash 1214 Free`, zero allowance, 200k / 32k) both serve the **1214** build (console + `models.dev`, 17 Dec 2026): AA's `/models/deepseek-v4-1-flash` (`Max`, II v5.1 37.7 @ USD 0.97, TB 4.1 53.0%, Omni v1.1 hall 64.2%), Vals TB 4.1 (44.95%) and official TB 4.1 (57.0%) use **1214**, while AA TB 4.0, Vals TB 4.0, GDPval-AA, AA-LCR, ARC-AGI-2, Zapier and Arena Agent (`667 tasks/mo` at 15 Dec p50 USD 0.15) stay on **1017** fallback (nearest same-family measurement).

## Evidence you can check

> **Evidence sets the direction and the equivalence band; the capability profile decides which evidence applies; efficiency breaks the ties capability leaves open. A leaderboard position on its own decides nothing.**

- **Artificial Analysis — Intelligence Index v5.1** (read 22 Dec 2026). The badge, the Antigravity line and the pool are derived from this one-version image, with **Terminal-Bench 4.1** as the terminal anchor. It is a launch-day, single-source read for Sonnet 5.6 and Opus 5.6, so leads inside the 1.05 band stay provisional; rows AA does not publish are `n/p`. Every v4.3.2 II / USD-per-task figure stays **frozen** and the two versions are never compared.
- **Vals — Terminal-Bench 4.0 / 4.1.** Vals' TB 4.0 rows are a side anchor (the main terminal anchor is AA's TB 4.1); its effort chart separates DeepSeek `max` from `high`. GLM-5.4 and MiniMax M4 TB 4.0 rows were added on 15 Dec 2026; TB 4.1 carries DeepSeek V4.1 Flash **1214** at 44.95% (read 17 Dec 2026).
- **Official Terminal-Bench 4.1.** AA's data now carries TB 4.1 (same 66 tasks, updated verifiers, scores moved ≤ 3 points), but per-vendor agent harnesses differ per arm and Claude is listed at `max` only, so official 4.1 serves only as a within-arm sanity check — never a cross-arm anchor for the badge.
- **ARC Prize — ARC-AGI-2.** Router-rung rows (read 15 Dec 2026) were wired into `deep-reasoning` CF1 where all three arms have a row; **out of the badge since iteration-70** until 5.6 rows publish; Arena Agent stays non-decisive because its signed, non-ratio score is excluded from performance.
- **Zapier AutomationBench 1.5.3 (`pass^5`).** Captured 9 Dec 2026; **out of the badge since iteration-70** until 5.6 rows publish (formerly the second `workflow-automation` anchor). Legacy Sonnet 5.5 `pass^5`: High 8 → XHigh 17 → Max 35 (USD 0.42 → 0.53 → 1.11).
- **Arena — Agent Arena, 12–15 Dec 2026** (HF dataset + Arena pages, cost p50): refreshes the informational `tasks/mo` column for the rated models (including `Step 5` Preview proxy at USD 0.79 → 19 tasks/mo on the USD 15 cap read 24 Dec 2026, was 76 on promo USD 60, `Hy4 flash` at USD 0.03 → 3,333 tasks/mo, and `DeepSeek 1214` p50 USD 0.15 → 667 tasks/mo); no existing tier flipped then; since 24 Dec 2026 Muse Spark 1.3 Contributor has left Go (pool 26 → 25) and Step 5 sits in Premium at 19 tasks/month.
- **Independent sources set the direction:** Artificial Analysis, DeepSWE v1.1 (with error margins), Agent Arena, Vals, FrontierSWE v2, ARC-AGI, Gray Swan. One vendor re-citing the same figure is one number, not two. **A direction needs two independent measurements that agree**; a single one decides only at `R = 3`. No interpolation between effort rungs; `n/p` is an answer; AA Elo intervals decide ties; the aggregate index only licenses the efficiency tie-break.
- **Revision watch:** Go console and Zen's `DeepSeek V4.1 Flash 1214 Free` twin both serve the **1214** build (verified 17 Dec 2026). AA (`artificialanalysis.ai/models/deepseek-v4-1-flash`), Vals TB 4.1 and official TB 4.1 now use **1214** where published; AA TB 4.0, Vals TB 4.0, GDPval-AA, AA-LCR, ARC-AGI-2, Zapier and Arena Agent keep **1017** fallbacks (`scripts/revision_watch.py` tracks missing 1214 anchors, networked, not in CI). Per-anchor revision tags are on the [evidence page](https://enzoo808.github.io/model-effort-router/evidence.html).

Raw numbers live in [`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md), [`skill/opencode-evidence.json`](skill/opencode-evidence.json) and [`skill/reference.md`](skill/reference.md); the [evidence page](https://enzoo808.github.io/model-effort-router/evidence.html) lays out every capability row's compared models, VR1 perf/E and badge cells. They are audit data and are **never loaded to route**, which keeps the token cost of a routing call low.

## Validation

`evals/routing/evals.json` is a deterministic regression set — **86 prompts** — graded by a pure-regex grader (no LLM in the loop). It checks the Claude model and effort, **both OpenCode picks** (model, effort, order), which side holds the badge, a non-trivial `Evidence:` line, required / forbidden text for the prompt-training gate, and the Rule OUT1 trailing-line guard.

```bash
python evals/routing/grade_routing.py --selftest --results-dir /tmp/x   # goldens vs grader
python scripts/check_policy_sync.py      # SKILL.md rule blocks == evals/policy/routing_policy.json
python scripts/check_opencode_pool.py    # pool, Step 4-OC rows, badge cells, per-model variants, consensus top-4, PO1 order
python scripts/check_antigravity.py      # Antigravity arm + CF1 badge table: derived from evidence, equal in SKILL.md, mirror and §31
python scripts/derive_antigravity_rows.py --selftest
python scripts/derive_badges.py --selftest
python scripts/derive_goldens.py --check # every golden's badge, Antigravity line and Evidence flags derive from its cf1 spec
python scripts/derive_goldens.py --check-pairs # every OpenCode pair and free pick derives too, Step 1 factual-recall gate included
python scripts/derive_goldens.py --selftest # negative self-test of the pair guard
python scripts/check_examples.py         # every worked example agrees with its golden
python scripts/check_readme_facts.py     # counts, pool size, iteration, tier tables and hero/social figures match the data
python scripts/build_evidence_page.py --check  # docs/evidence.html matches opencode-evidence.json and the derive scripts
python scripts/build_gallery_page.py --check   # docs/gallery.html matches evals/routing/evals.json
python scripts/build_routing_map.py --check    # the routing map in docs/index.html matches the derive scripts
python scripts/build_reliability.py --check    # the reliability table in docs/index.html matches the cold-run result files
python scripts/check_mirror_rules.py     # every SKILL.md rule id is carried or declared in the Turkish mirror (claude-ai/)
python scripts/check_local_paths.py      # no file carries a home-directory path or a local account name
python scripts/check_local_paths.py --selftest # negative self-test of that guard
```

These are exactly what [`checks.yml`](.github/workflows/checks.yml) runs on every push and pull request. 86 deterministic regression prompts guard the routing rules; the trigger eval is a proxy (nested `claude -p` cannot authenticate in the build environment).

**Where it stands (29 Dec 2026, iteration-78):** the OpenCode `#2` next to Gemini 4 Argon is now written out in each of the six Rule GM1 rows, because Sonnet 5.6 copied it from a worked example (24/24 cases on both models, 143 of 144 runs; no golden moves). Before that (iteration-77): Rule H1 now says that looking up or recalling a fact is `research-synthesis` at every depth, so it never goes to Haiku 5.5 (54 cold runs on Sonnet 5.6 and Opus 5.6, all passed; no golden moves). Before that (iteration-76): SubQ Savant 1.4/1.5 Go limits doubled (USD 30 → 60; they stay unrated watch models, so no pick, badge cell or golden moves). Before that (iteration-75): Muse Spark 1.3 Contributor left Go and leaves the pool (25 rated models; Rule NC1 now only unlocks Antigravity); Step 5's limit fell to USD 15, so VR1 puts it in Premium (19 tasks/month on the old Preview proxy) and the `research-synthesis` right-hand `#2` follows the derivation to GLM-5.3-Flash. No badge cell and no golden changed; the cold run for the iteration-75 touched cases is pending (`evals/routing/results/iteration-75/coldrun-list.md`). Cold run (iteration-73): Opus 5.6 82/82, Sonnet 5.6 82/82, Haiku 5.5 48/86 ([Reliability](https://enzoo808.github.io/model-effort-router/#reliability)). Browser work can be recommended on Antigravity (Rule BR1); desktop control stays with Claude. Since iteration-70: Roster Sonnet/Opus 5.6 (5.5 legacy) under S-B2, AA v5.1 image with TB 4.1 anchor, AG+H (Helium), Rule A1 Opus-`max` then Fable-`max` path; Zapier/ARC out of the badge until 5.6 rows publish.

<details>
<summary><b>Known limits, stated plainly</b></summary>
<br>

- **The trigger eval is a proxy.** Run `evals/trigger/run_trigger.py` from a logged-in terminal for the real number.
- **The biology gate is fixed at `high` effort.** Its classifiers may block research tasks; on the first flagged request Claude Code moves the session to Opus 5, later biology-flagged requests are refused.
- **The 1000+ files gate fixes the model, not the effort.** It selects Opus 5.6 at the task's own D rung: `high` at `D = 2`, `xhigh` at `D = 3` (`max` only under M1).
- **Prices, caps and training terms are dated.** They are a snapshot and OpenCode Go can change them — corrections with a primary source are the most valuable contribution.
- **The badge says which model is best, not which quota to spend.** Where the Antigravity or Claude line leads cleanly, the badge goes there even if your OpenCode quota is fuller; say a limit is reached and that arm leaves the comparison.
- **Only `SKILL.md` is the source of truth** for routing; the `claude-ai/` fallback is a hand-synced derivative.

</details>

## FAQ

<details>
<summary><b>What is model-effort-router?</b></summary>
<br>
It is a Claude skill that scores a task, checks independent benchmarks, and replies in five lines: one Claude model × effort, one Antigravity Gemini 4 model and rung, two ordered OpenCode Go picks, one `OpenCode Free:` Zen twin (Rule FR2), and one `Evidence:` sentence — then marks one ecosystem ✅ RECOMMENDED AI. It never runs the task.
</details>

<details>
<summary><b>How do I install it in Claude Code or claude.ai?</b></summary>
<br>
Claude Code: run the one-liner in [Quick start](#quick-start), or clone the repo and run `./install.sh` (`install.ps1` on Windows). claude.ai: turn on code execution, then upload the latest `model-secici.zip` under Settings → Features → Custom Skills. Both routes, with a verify step, are in [Install](#install).
</details>

<details>
<summary><b>Does it run my task? Does it need an API key?</b></summary>
<br>
No, it only routes — it prints the model and effort to use, and you run the task yourself in Claude, Antigravity or OpenCode. No API key either: the skill is a folder of text and JSON files — no Python, Node or API key. An OpenCode Go plan is optional and only needed if you want to act on the `OpenCode:` line.
</details>

<details>
<summary><b>How is the ✅ RECOMMENDED AI badge decided?</b></summary>
<br>
Rule CF1 compares the Claude line, the Antigravity line, OpenCode `#1` and OpenCode Free (`FR`, Rule FR2) on the task's own anchors at the rung each line runs. A clean lead needs performance ≥ 1.05× every rival on at least two agreeing anchors with none opposing; anything else is a tie that goes OpenCode Free, OpenCode, Antigravity, then Claude — except at `D = 3`, where Rule TL1 bars any rated arm with `perf < best / 1.5` from taking a tie or fixed-order badge. See [How it decides](#how-it-decides).
</details>

<details>
<summary><b>Which model should I run the router with?</b></summary>
<br>
Opus 5.6 or Sonnet 5.6. In the iteration-73 cold run (22 Dec 2026, one run per case) both gave the expected answer on every case they ran: Opus 5.6 **82/82**, Sonnet 5.6 **82/82**. A safety classifier stopped the other 4 cases, all exploit-code prompts, so they are not graded. Haiku 5.5 passed **48/86** and put the badge on the wrong line in 6 cases; use it for the tasks the router sends it, not to run the router. Details: [Reliability](https://enzoo808.github.io/model-effort-router/#reliability).
</details>

<details>
<summary><b>Which models does it cover?</b></summary>
<br>
Six Claude models (Haiku 5.5, Sonnet 5.6, Opus 5.6, Opus 4.8, Fable 5.2, Mythos 5.2), 25 rated OpenCode Go models in tiers, and Gemini 4 Neon / Carbon / Hydrogen and Gemini Helium on Antigravity. Muse Ember 1.1 is verified working from Türkiye (Meta's Geographic Use Policy still lists limited regions). The full list is in [The model pool](#the-model-pool).
</details>

<details>
<summary><b>Can it send browser work to Antigravity?</b></summary>
<br>
Yes. When driving or checking a web page is the main work, no comparable benchmark separates Claude and Antigravity, so the cell is a tie and the fixed order gives Antigravity the badge (Rule BR1). It needs a personal Google account and a current app. Desktop apps, alone or mixed with a browser, go to Claude, and OpenCode is gated for both.
</details>

<details>
<summary><b>Does it recommend subagents or the Orchestrator?</b></summary>
<br>
Yes, as optional quota/mechanism suffixes inside the existing lines — never as a quality claim, because no independent measurement of main-plus-cheaper-subagent or Orchestrator pairs exists. When Claude is Sonnet 5.6 or Opus 5.6 (`D ≥ 2`, `R ≤ 2`, `W ≥ 2`, `C ≥ 2`) on `agentic-code`, `long-context` or `research-synthesis` when the prompt itself asks for a read-only stage, it appends `· subagents: Haiku 5.5 medium` and an auto `Subagents:` line advising per-call `model: haiku` instead of `CLAUDE_CODE_SUBAGENT_MODEL`. When a task routes to `opusplan`, or whenever the Antigravity line names Gemini 4 Carbon or Neon without `— not recommended`, the Antigravity line appends `· Orchestrator: planner Neon high, executor Helium high` without changing the AG2 model or rung; Hydrogen and TG1 lines get none. Rule SUB4 bars both suffixes from affecting CF1 perf, ties, the badge or `Evidence:`; Opus-plus-Sonnet fan-out (`SUB2`) remains parked until independent benchmarks exist.
</details>

<details>
<summary><b>How does it protect the Claude 5-hour window and the OpenCode Go allowance?</b></summary>
<br>
It picks the best-fit model for this prompt on each arm, compared on independent benchmarks; inside each arm it starts from the lowest-quota model × effort that stays on the task's capability frontier, and keeps premium models as escalation only. Go's paid models share one allowance, so switching models does not refill it; say a limit is reached and that arm leaves the comparison.
</details>

<details>
<summary><b>My chat adds its own recommendation after the router's answer. What do I do?</b></summary>
<br>
The badge is the router's recommendation, and chat models sometimes add a comment of their own. Add this sentence to your claude.ai **Settings → Preferences** (or Project instructions): *"After a model-secici answer, add no comment, advice or summary; reply with the code block only and never recommend a different model."* If a contradiction repeats, report it as an issue with a screenshot.
</details>

<details>
<summary><b>How current is the benchmark data?</b></summary>
<br>
The routing policy is **iteration-78** (29 Dec 2026), and the AA Intelligence Index column is **v5.1** (22 Dec 2026, launch-day single source); prices, caps and training terms are dated per row. See [Evidence you can check](#evidence-you-can-check).
</details>

## Repository map

```text
skill/                       The skill itself — only SKILL.md is read when routing
  SKILL.md                   Routing rules (the single source of truth)
  opencode-benchmarks.md     OpenCode evidence, per model, with sources
  opencode-evidence.json     Machine-readable evidence the checks derive from
  reference.md               Claude prices, limits, benchmark notes (audit data)
evals/                       Regression set, grader, policy mirror, recent run history
scripts/                     Consistency checks and evidence tooling (incl. revision_watch.py)
docs/                        Pages site, how it works, assets + DESIGN.md, launch notes
claude-ai/                   Plain-text fallback when code execution is off
install.sh · install.ps1     One-command installs for Claude Code
.github/                     CI checks, issue forms, PR template
CHANGELOG.md                 Every policy iteration, newest first
```

## Contributing

Corrections to model specs, prices, caps, training terms, effort defaults or **benchmark records** are very welcome — cite the primary source and put the harness, effort and date next to the number. Rule changes must keep the checks above green. See **[CONTRIBUTING.md](CONTRIBUTING.md)**. Bug reports and data corrections use the issue forms; questions and routing results are welcome in [Discussions](https://github.com/enzoo808/model-effort-router/discussions).

## License

MIT — see [LICENSE](LICENSE).

<div align="center">
<br>

*Routes across Claude, Antigravity, OpenCode Go and OpenCode Free by capability and protects each subscription's limits.*

</div>
