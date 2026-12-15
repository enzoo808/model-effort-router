<div align="center">

<img src="docs/assets/hero.svg" alt="model-effort-router — the best-fit model and effort for the task, on Claude, Antigravity and OpenCode Go. It routes. It doesn't run." width="100%">

<br>

[![checks](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml/badge.svg)](https://github.com/enzoo808/model-effort-router/actions/workflows/checks.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)](LICENSE)
[![Claude Code skill](https://img.shields.io/badge/Claude_Code-skill-d2a8ff?style=flat-square)](#-install)
[![claude.ai](https://img.shields.io/badge/claude.ai-custom_skill-58a6ff?style=flat-square)](#-install)
[![OpenCode Go](https://img.shields.io/badge/OpenCode-Go-3fb950?style=flat-square)](#-install)
[![Policy](https://img.shields.io/badge/policy-iteration--59-8b949e?style=flat-square)](CHANGELOG.md)
[![Regression evals](https://img.shields.io/badge/regression_evals-84-8b949e?style=flat-square)](#-validation)

**[Quick start](#-quick-start)** · **[Install](#-install)** · **[Read the answer](#-reading-the-answer)** · **[How it works](#-how-it-decides)** · **[Examples](#-examples)** · **[Evidence](#-built-on-evidence-not-vibes)** · **[Changelog](CHANGELOG.md)** · **[🇹🇷 Türkçe](README.tr.md)**

</div>

<br>

> ### Paste a task. Get the model and effort to run it on.
> For **Claude**, **Antigravity** (Google AI Pro, when allowed) *and* your **OpenCode Go** plan — plus which to use. It never runs the task. It only routes it.

**Which Claude model and effort should I use?** **Sonnet vs Opus effort**, the **OpenCode Go model choice**, and **Gemini 4 Neon / Carbon / Hydrogen in Antigravity** all get one answer: `model-effort-router` scores your task, checks it against independent benchmarks, and replies in four lines — a Claude model and effort, one Antigravity Gemini model and rung, two ordered OpenCode Go picks, and one `Evidence:` sentence. It is a [Claude skill](https://docs.claude.com/en/docs/claude-code/skills) that never runs your task; it only routes it. Its output is English, and it routes prompts written in any language. Picking the biggest model by reflex burns what actually runs out — **Claude's 5-hour window** and **OpenCode Go's one shared monthly allowance** — so it picks the best-fit model for this prompt on each arm, compared on independent benchmarks; inside each arm, the lowest-quota model × effort that clears the bar.

<div align="center">
<img src="docs/assets/demo.svg" alt="Terminal demo: a 40-file refactor gets the badge on Antigravity (Hydrogen high); a production race condition ties within 1.05 on HLE-Diamond, CritPt v2 and ARC-AGI-2 and the fixed order gives Antigravity (Gemini 4 Neon xhigh)" width="860">
</div>

<br>

## ⚡ Quick start

<div align="center">
<img src="docs/assets/steps.svg" alt="Step 1: install the skill for Claude Code (./install.sh) or upload the claude.ai zip. Step 2: start a new Claude Code session. Step 3: type /model-secici and your task — the answer covers Claude, Antigravity and OpenCode Go; Antigravity and OpenCode need no separate install." width="860">
</div>

<br>

Pick the line for your system. Each one installs the skill into `~/.claude/skills/model-secici`:

**macOS / Linux — no clone needed:**

```bash
mkdir -p ~/.claude/skills/model-secici && curl -fsSL https://github.com/enzoo808/model-effort-router/archive/refs/heads/main.tar.gz \
  | tar -xz --strip-components=2 -C ~/.claude/skills/model-secici model-effort-router-main/skill
```

**Windows (PowerShell):**

```powershell
git clone https://github.com/enzoo808/model-effort-router.git; cd model-effort-router; powershell -ExecutionPolicy Bypass -File .\install.ps1
```

`-ExecutionPolicy Bypass` applies to this one run only; Windows' default policy often blocks local scripts.

Then open a **new** Claude Code session and ask:

```text
/model-secici  Refactor the payment module across these 40 files to the new idempotency-key API and make the tests pass
```

That's it. Prefer a different route (claude.ai, a single project, or acting on the answer in OpenCode)? See **[Install](#-install)** below. Something not working? See **[Troubleshooting](#troubleshooting)**.

<br>

## ✨ What you get

<table>
<tr>
<td width="33%" valign="top">

### 🔀 Three arms, one answer
A **Claude** pick, one **Antigravity** Gemini model, **two OpenCode models** in order (`#1`, `#2`) — each with *its own* effort — and **one** ✅ recommendation.

</td>
<td width="33%" valign="top">

### 🧮 A badge that's computed
The badge goes to the model that works best for *this* prompt: the Claude line, the Antigravity line and OpenCode `#1` are compared on the task's own benchmarks at the rung each runs (Rule CF1). A clean lead needs perf ≥ 1.05× on at least two agreeing anchors with none opposing; a single unopposed anchor decides only at `R = 3` (`low-confidence`), and any other tie goes by the fixed order OpenCode, Antigravity, Claude — never by price.

</td>
<td width="33%" valign="top">

### 💸 Quota-aware
Inside each arm, protects what really runs out: Claude's 5-hour window and Go's **shared allowance**. Premium models are escalation only.

</td>
</tr>
<tr>
<td valign="top">

### 🔬 Evidence-bound
A benchmark only counts if it measures what your task needs, and a direction needs **two independent measurements that agree**.

</td>
<td valign="top">

### 🔒 Confidential by default
Models that log or train on prompts are out unless *you* say the work is non-confidential.

</td>
<td valign="top">

### ✅ Verifiable
84 deterministic regression prompts, a regex grader and consistency checks that run in CI — see [Validation](#-validation).

</td>
</tr>
</table>

<details>
<summary><b>How it differs from a typical "model picker"</b></summary>

<br>

| | Typical "model picker" | **model-effort-router** |
|---|---|---|
| **Scope** | One vendor, a model name | **Three arms**, a model **and its effort level**, side by side |
| **Output** | "Use the strongest model" | Claude pick + Antigravity pick + two ordered OpenCode picks with their own efforts + **one** recommendation |
| **Basis** | Vibes, leaderboard rank | **Task-bound evidence**, comparability checked first |
| **Cost model** | "Cheaper is better" | The 5-hour window and **Go's shared allowance** |
| **Risk** | Bigger model for scarier work | **Risk raises human oversight, not model tier** — you get a review note, not a pricier model |
| **Privacy** | Not considered | **Confidential by default** |
| **Honesty** | Always sounds sure | Flags `low-confidence` rows, says `n/p` (not published) instead of guessing, never interpolates between effort rungs |

</details>

<br>

## 🚀 Install

### Before you start

| You need | Why |
|---|---|
| **[Claude Code](https://docs.claude.com/en/docs/claude-code/quickstart)** *or* a **claude.ai** Pro / Max / Team / Enterprise plan with **code execution** on | The skill runs inside Claude. |
| `git` *(only for the clone routes)* | The one-liner above and the zip need no git. |
| An **OpenCode Go** plan *(optional)* | Only needed if you want to *act on* the `OpenCode:` line. The router works without one. |

The skill itself needs no Python, no Node, no API key — it is a folder of text and JSON files.

### Choose your route

<details open>
<summary><b>① Claude Code — for every project</b> (recommended)</summary>

<br>

Installs at *user scope*, so `/model-secici` works in every project on this machine.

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
```

**Verify** — the folder must hold `SKILL.md` directly (not in a sub-folder):

```bash
ls ~/.claude/skills/model-secici
# SKILL.md  opencode-benchmarks.md  opencode-evidence.json  reference.md
```

Now **start a new Claude Code session** (skills are loaded at start-up) and run `/model-secici <your task>`.
It also fires on plain questions like *"which model should I use for this?"*

</details>

<details>
<summary><b>② Claude Code — for one project / your team</b></summary>

<br>

Put the skill *inside the repository* so everyone who clones it gets it:

```bash
mkdir -p .claude/skills/model-secici
cp /path/to/model-effort-router/skill/*.md /path/to/model-effort-router/skill/*.json .claude/skills/model-secici/
git add .claude/skills/model-secici && git commit -m "Add model-secici skill"
```

</details>

<details>
<summary><b>③ claude.ai / Claude Desktop</b> (native custom skill)</summary>

<br>

1. Download `model-secici.zip` from the [latest release](https://github.com/enzoo808/model-effort-router/releases/latest), or build it with `.\build-claude-ai-zip.ps1` (the zip is generated at release time, not committed).
2. Open **claude.ai → Settings → Features** and make sure **code execution** is on.
3. Under **Custom Skills**, choose **Upload** and select the zip.
4. In a chat, ask *"which model should I use for: …"* followed by your task.

No code execution on your plan? Use the plain-text fallback in [`claude-ai/instructions.tr.md`](claude-ai/instructions.tr.md) (Turkish).

</details>

<details>
<summary><b>④ OpenCode Go</b> — acting on the answer</summary>

<br>

OpenCode has no skill mechanism: the router just prints an `OpenCode:` line and you apply it.

1. Take `#1` from the line, e.g. `DeepSeek V4.1 Flash · effort: max`.
2. In OpenCode, select the model as **`opencode-go/<model-id>`**.
3. Set the effort with **`variant_cycle`** (`ctrl+t`) until it shows the effort the router named — or pick it directly with `#variant`: `opencode run --model opencode-go/deepseek-v4.1-flash#high "…"` (the same `provider/model#variant` form works in agent and command `model` fields; the root `model` setting keeps no variant).
   MiMo-V2.6 exposes no variants (thinking is always on), so the router writes `default` and there is nothing to cycle.
4. If `#1` errors or is overloaded, use `#2`. If Go says a limit is reached, or the result falls short, tell the router (see [Writing a good prompt](#writing-a-good-prompt)): every paid Go model draws on the same allowance, so it names what still helps (a Zen free twin, Extra Usage, or Claude); a shortfall escalates.

</details>

<details>
<summary><b>⑤ Claude Code — as a plugin (marketplace)</b></summary>

<br>

```text
/plugin marketplace add enzoo808/model-effort-router
/plugin install model-secici@model-effort-router
```

Plugin skills are namespaced under the plugin name; after install, the skill runs as `/model-secici:model-secici` in a new session.

</details>

### Update · uninstall

**Update** — repeat the route you used. Installed with the one-liner? Run the Quick start command again. Installed from a clone?

```bash
cd model-effort-router && git pull && ./install.sh
```

On Windows, `git pull` and then run `powershell -ExecutionPolicy Bypass -File .\install.ps1` again.

**Uninstall:**

```bash
rm -rf ~/.claude/skills/model-secici
```

On Windows, delete `%USERPROFILE%\.claude\skills\model-secici`.

### Troubleshooting

| Symptom | Fix |
|---|---|
| `/model-secici` isn't listed | Start a **new** session — skills load at start-up. Then check that `~/.claude/skills/model-secici/SKILL.md` exists (not `.../model-secici/skill/SKILL.md`). |
| The one-liner extracts nothing | `curl` and `tar` must be on your `PATH`; on Windows use the PowerShell line or the zip. |
| `install.ps1` fails with \"running scripts is disabled\" | You ran it without the bypass flag: `powershell -ExecutionPolicy Bypass -File .\install.ps1` |
| claude.ai rejects the upload as "invalid characters" | Build the zip with `build-claude-ai-zip.ps1`, which writes forward slashes. Zips made with Windows' own tools use backslashes. |
| It only prints a `Clarify:` line | Working as designed: the prompt was ambiguous. Answer the question and ask again — see [writing a good prompt](#writing-a-good-prompt). |
| It doesn't fire on a plain question | Use the explicit `/model-secici …` command. |

<br>

## 🔎 Reading the answer

```text
Claude:   Sonnet 5.5 · effort: xhigh
Antigravity: ✅ RECOMMENDED AI · Gemini 4 Hydrogen · effort: high
OpenCode: #1 DeepSeek V4.1 Flash · effort: max · #2 GLM-5.3-Flash · effort: max
Evidence: Tie within 1.05 on TB 4.0 and FrontierCode-AA 2.0: the fixed order OpenCode, Antigravity, Claude gives Antigravity (Gemini 4 Hydrogen high).
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri); …
```

| Line | What it tells you |
|---|---|
| `Claude:` | The one Claude model and effort to use if you pick Claude (plus `· subagents: Haiku 5.5 medium` under Rule SUB1 when `R ≤ 2`, `W ≥ 2`, `C ≥ 2` has a read-only exploration phase). |
| `Antigravity:` | One Gemini 4 model and picker rung (`Neon` / `Carbon` / `Hydrogen`), always — the router only recommends, so the line never reads as if the prompt cannot run there (and appends `· Orchestrator: planner Neon high, executor Hydrogen high` on `opusplan` tasks under Rule SUB3). Where a gate fires (offensive security, biology, computer use, latency-bound work, contexts over 512k, or `AG-OPT: unconfirmed` on confidential work) it ends `— not recommended: <reason>` and cannot take the badge; only Claude-only tools (TG1) print `use Claude`. Shipped with `AG-OPT: confirmed` — set it to `unconfirmed` in `SKILL.md` to mark the arm not recommended for confidential work again. |
| `OpenCode:` | **Two** Go models in order — `#1` is the pick, `#2` the runner-up (use it if `#1` errors or is overloaded) — each with the effort OpenCode actually offers for it (`low` / `high` / `max`, `xhigh`, or `default`). |
| `✅ RECOMMENDED AI` | The ecosystem whose model works best for this prompt (Rule CF1). Exactly one badge; **every answer still prints all four lines, then stops** (Rule OUT1: nothing after the last line — no extra recommendation, comment, translation or question). |
| `Evidence:` | One sentence naming the arm that leads and the benchmark(s). `low-confidence` = `R = 3` single unopposed anchor lead; `tie` = within 5%, unrated, or single-anchor/disagreeing at `R ≤ 2` (fixed order OpenCode, Antigravity, Claude, filtered at `D = 3` by Rule TL1 when a rated arm trails below `best / 1.5`; names any single-anchor leader in ≤ 12 words). |
| *Extra lines* | Added only when they matter: a human-review note at high risk, DeepSeek's peak-hours pricing, `/fast` availability, an `Ultracode:` or `Subagents:` hint, data-policy warnings. |
| `Clarify:` | Instead of everything above, when the prompt is too ambiguous to route. |

> **If the Claude line ends in `· ultracode`**, the router adds an `Ultracode:` line. Start the prompt you then run in Claude Code with `ultracode:` to run *only that task* as a workflow; `/effort ultracode` would keep it on for the whole session and spend your limits faster. The flag appears only on jobs over 30 minutes where 100+ units each need judgement, or where three workloads feed each other (a build, a data backfill, a check against the deployed result) — running CI and updating the README or CHANGELOG after a change does not count.

### Writing a good prompt

The router scores **R**isk, **D**epth, **W**idth and **C**ontext from your wording, so tell it:

- **What and how big** — "40 files", "400 pages", "200 reviews", not just "refactor".
- **What done looks like** — "make the test suite pass", "one reconciliation table".
- **The stakes** — "goes to prod tonight", "labels go to print".

Words that change the answer:

| Say | Effect |
|---|---|
| *"this is non-confidential"* | Unlocks GPT 6 Luna, Muse Spark 1.3 and Gemini 4 Argon, which keep or train on prompts. Never assumed from tone. |
| *"an earlier OpenCode attempt fell short"* | Escalates: `#2` becomes a premium OpenCode model. If OpenCode held the badge at `D ≥ 2`, it moves to Claude; an Antigravity or Claude lead is unchanged. |
| *"my Go allowance is used up"* (or nearly) | Switching Go models does not help: they all draw on one allowance. `Evidence:` names what does — a Zen free twin, Extra Usage (paid from credit) or the Claude line. |

<br>

## 🧭 How it decides

```mermaid
flowchart LR
    P(["your task"]) --> G0{"Step 0<br/>quality gate"}
    G0 -- vague --> C[/"one Clarify: line"/]
    G0 -- clear --> G1["Step 1<br/>hard gates"]
    G1 --> S["Steps 2–3<br/>capability profile<br/>+ R · D · W · C"]
    S --> A["Step 4<br/>Claude model × effort"]
    S --> B["Step 4-OC<br/>two OpenCode models,<br/>each with its effort"]
    A --> E["Step 5<br/>evidence · equivalence<br/>· dominance"]
    B --> E
    E --> R(["Step 6 — one ✅ badge<br/>+ Evidence sentence"])
    R --> Q["Step 7<br/>quota and data-policy<br/>guards"]
```

Every task is scored on four axes, each 0–3:

| Axis | Question it answers | What it drives |
|---|---|---|
| **R** — Risk | How bad is a wrong answer? | Human-review note (never a bigger model) |
| **D** — Depth | How hard is the thinking? | Model tier and effort level |
| **W** — Width | How many independent pieces or phases? | `ultracode` workflow flag, `opusplan` |
| **C** — Context | How much has to fit? | Models that can hold it |

The decision principle, in one sentence:

> **Pick the best-fit model × effort for this prompt on each arm, compared on independent benchmarks; inside each arm, select the lowest-quota combination that stays on the task-specific capability frontier.** Prefer the stronger candidate when the task-relevant difference is meaningful; prefer the more quota-efficient one when capability sits inside a defensible equivalence band.

Not "always cheapest". Not "always strongest". Not "highest benchmark wins".
Step-by-step detail, with every gate and rule: **[docs/how-it-works.md](docs/how-it-works.md)**.

<br>

## 🧪 Examples

| Task | Claude | Antigravity | OpenCode `#1` · `#2` | Recommended |
|---|---|---|---|---|
| Label 200 reviews positive/negative | `Haiku 5.5 · low` | Hydrogen `low` | DeepSeek V4.1 Flash `low` · MiMo-V2.6-Flash `default` | **OpenCode** — `D=0`: no capability row decides, the lines tie and the fixed order starts with OpenCode |
| Refactor the payment module across 40 files | `Sonnet 5.5 · xhigh` | Hydrogen `high` | DeepSeek V4.1 Flash `max` · GLM-5.3-Flash `max` | **Antigravity** — tie within 1.05 on TB 4.0 and FrontierCode-AA 2.0 (Hydrogen 54.0 / 36.3 vs Sonnet `xhigh` 57.1 / 35.6); fixed order gives Antigravity |
| Stand up staging from scratch (Terraform, 12 services, seed, smoke) | `Sonnet 5.5 · xhigh · ultracode` | Hydrogen `high` | GLM-5.3-Flash `max` · DeepSeek V4.1 Flash `max` | **Claude** — build, seed and a smoke run on the deployed env feed each other (MECH1); OpenCode and Antigravity have no workflow runtime |
| Find the race condition that flakes in prod | `Opus 5.5 · xhigh` | Neon `xhigh` | DeepSeek V4.1 Flash `max` · GLM-5.3-Flash `max` | **Antigravity** — tie within 1.05 on HLE-Diamond, CritPt v2 and ARC-AGI-2: fixed order gives Antigravity (Gemini 4 Neon xhigh) |
| Design the irreversible transaction boundary | `Opus 5.5 · max` + review note | Neon `xhigh` | DeepSeek V4.1 Flash `max` · Hy4 `high` | **Antigravity** — `D=3`, `R=3`: tie within 1.05 on HLE-Diamond, CritPt v2 and ARC-AGI-2 — fixed order gives Antigravity |
| Redesign auth for 200 services from scratch | `opusplan · plan: max · execute: medium` + review note | Neon `xhigh` · Orchestrator: planner Neon high, executor Hydrogen high | Hy4 `high` · DeepSeek V4.1 Flash `max` | **Claude** — `opusplan` mechanism (MECH1); deep-reasoning has no clean direction |
| Exploit PoC for a CVE | `Opus 4.8 · xhigh` | Neon `xhigh` — not recommended | `use Claude` | **Claude** — OpenCode declines this gate; Antigravity has no verified evidence |
| *"Fix this code"* | *(no model, no badge — it asks: which code? broken how? done = ?)* | | | |

<details>
<summary><b>13 more worked examples</b></summary>

<br>

| Task | Claude | Antigravity | OpenCode `#1` · `#2` | Recommended |
|---|---|---|---|---|
| Summarise a 2-page transcript into five bullets | `Haiku 5.5 · medium` | Hydrogen `low` | DeepSeek V4.1 Flash `low` · GLM-5.3-Flash `low` | **OpenCode** — `D=1`: the lines tie, OpenCode first |
| Draft the weekly steering-committee status memo | `Sonnet 5.5 · medium` | Hydrogen `low` | DeepSeek V4.1 Flash `low` · GLM-5.3-Flash `low` | **OpenCode** — `D=1`: the lines tie, OpenCode first |
| Live-chat reply, first words within about a second | `Haiku 5.5 · low` | Hydrogen `low` — not recommended | DeepSeek V4.1 Flash `low` · MiMo-V2.6-Flash `default` | **OpenCode** — first-token bound; Antigravity is not recommended (no first-token row), DeepSeek 1017 streams 142 tok/s |
| Which year did the EU AI Act's GPAI obligations start? | `Sonnet 5.5 · low` | Hydrogen `low` | GLM-5.3-Flash `low` · MiMo-V2.6-Flash `default` | **OpenCode** — `D=0`: the lines tie, OpenCode first (factual recall excludes Haiku and DeepSeek) |
| Bump `MAX_RETRIES` 3→5 in the prod config | `Sonnet 5.5 · low` + review note | Hydrogen `low` | DeepSeek V4.1 Flash `low` · GLM-5.3-Flash `low` | **OpenCode** — `D=0`, `R=3`: the lines tie, OpenCode first; review note |
| Wire a Jira → Slack → on-call n8n flow | `Sonnet 5.5 · xhigh` | Hydrogen `high` | GLM-5.3-Flash `max` · DeepSeek V4.1 Flash `max` | **OpenCode** — tie on AutomationBench-AA and Zapier 1.5.3 pass^5 (`Hydrogen high` leads AutomationBench-AA alone); fixed order gives OpenCode |
| Summarise 400 pages of filings into one memo | `Sonnet 5.5 · high` | Hydrogen `high` | DeepSeek V4.1 Flash `max` · GLM-5.3-Flash `max` | **OpenCode** — tie on AA-Briefcase and GDPval-AA (anchors disagree: AA-Briefcase Claude vs GDPval-AA OpenCode) |
| Read 30 scanned receipts into a reconciliation table | `Sonnet 5.5 · high` | Hydrogen `high` | DeepSeek V4.1 Flash `max` · MiMo-V2.6-Flash `default` | **OpenCode** — tie on GDP.pdf (`Hydrogen high` leads GDP.pdf alone); fixed order gives OpenCode |
| Non-confidential conference pricing deck | `Sonnet 5.5 · high` | Hydrogen `high` | DeepSeek V4.1 Flash `max` · MiMo-V2.6-Flash `default` | **OpenCode** — tie on AA-Briefcase and GDPval-AA (anchors disagree: AA-Briefcase Claude vs GDPval-AA OpenCode) |
| Read 3 regulator pages before labels go to print tonight | `Sonnet 5.5 · high` + review note | Hydrogen `high` | GLM-5.3-Flash `max` · GLM-5.3 `max` | **Antigravity** — `R=3`: Hydrogen `high` leads Omniscience hallucination (8.7% vs Sonnet 63.6%) while accuracy ties within 1.05, low-confidence; `R=3` review note |
| An earlier OpenCode attempt at a 30-file migration fell short | `Sonnet 5.5 · xhigh` | Hydrogen `high` | DeepSeek V4.1 Flash `max` · GLM-5.3 `max` | **Antigravity** — Rule A1-OC swaps `#2` to GLM-5.3; the badge stays with Antigravity (tie within 1.05 with Sonnet `xhigh` on TB 4.0 and FrontierCode-AA 2.0, fixed order) |
| My Antigravity quota is used up — design a new ordering scheme | `Opus 5.5 · xhigh` | Neon `xhigh` | Hy4 `high` · DeepSeek V4.1 Flash `max` | **Claude** — the arm leaves the comparison (CF1 b): Claude takes the badge |
| Call somatic variants from tumour/normal exomes | `Fable 5.2 · high` | Neon `xhigh` — not recommended | `unverified — use Claude` | **Claude** — availability gate; its biology classifiers can block research tasks |

</details>

<br>

## 🧱 The model pool

**Claude arm** — one model and one effort, picked by depth and context:

| Model | Role |
|---|---|
| **Haiku 5.5** | The light-quota pick for small, shallow work (`D ≤ 1` reading and transform tasks) |
| **Sonnet 5.5** | Daily work, the default start |
| **Opus 5.5** | Flagship for hard agentic code (`D = 3`) |
| **Opus 4.8** | Legacy — kept only for the offensive-security gate (fast mode removed 30 Nov 2026) |
| **Fable 5.2** | Frontier scale (1000+ files) and biology-adjacent R&D (`/fast` available) |
| **Mythos 5.2** | Fable 5.2 with permissive safeguards — Life Sciences Verification Program only |

**OpenCode Go arm** — the **23 rated models**, in tiers. Go's paid models share **one** allowance, counted over 5-hour, weekly and monthly windows; each model's monthly limit is its weight on it, so what matters is how many *real* agent tasks the allowance buys on that model (Go Plus, USD 40, raises each limit 2–4×). Tier membership is **by data** (Rule VR1: share = `100 ÷ tasks_mo` at or below the 2% ceiling); the task counts below are one informational Arena snapshot (12 Dec 2026, HF dataset, cost p50, every row from the same release):

| Tier | Models | Role |
|---|---|---|
| **Routable** — the default pairs | MiMo-V2.6-Flash 857 · DeepSeek V4.1 Flash 588 · GLM-5.3 156 · GLM-5.3-Flash 316 · Hy4 105 · MiMo-V2.6-Pro 88 | 88–857 tasks a month on the allowance (share at or below the 2% ceiling — VR1) |
| **Non-confidential only** | GPT 6 Luna 150 · Muse Spark 1.3 95 | Offered only if you say the work isn't confidential — some of them train on prompts |
| **Premium** — escalation only | Qwen4 Max 8 · Qwen3.8 Max 9 · Kimi K3 11 · Grok 4.7 4 · Kimi K3.1 Pro 40 · GLM-5.4 15 · MiniMax M4 22 | 4–40 tasks a month (above the VR1 ceiling — Kimi K3.1 Pro 2.5%); never in a routed pair, only as `#2` after a stated shortfall |
| **Gemini (GM1)** — overlay | Gemini 4 Argon | Go's plain `gemini-4-argon` (Not used / 55 days — docs/go, 1 Dec 2026): the confidential default eliminates it, Rule NC1 returns it; `#1` only at `D = 3` / `R = 3` on six rows, USD 15 limit (Go console, 3 Dec 2026) — not a default pair |
| **Unrated** — never selected | Qwen3.8 Flash | Every row under that name is "Qwen3.8-Flash-Next", a different open-weights model; `n/p` |
| **Dominated** | DeepSeek V4 Pro · MiniMax M3 · Kimi K2.7 Code · Qwen3.7 Plus · Claude Haiku 5.5 · Gemini 3.8 Flash | Rated and tracked; no row ever emits them |

> Effort is the variant OpenCode *actually offers for that model* (`low` / `high` / `max`, `xhigh`, or `default`), never a value it would reject. DeepSeek V4.1 Flash writes `D ≤ 1` `low` and `D ≥ 2` `max` (`high` is offered but never emitted: AA-Briefcase and the Vals Terminal-Bench 4.0 effort chart separate it from `max`; this reverts the iteration-26 three-rung rule). DeepSeek's cap is USD 100 and its zero-retention agreement is valid through 31 Dec 2026 (Go's page also says to select **Global** under Settings → Privacy → Regions for DeepSeek; the default regions are Europe & United States). Go has served the **1214** build of DeepSeek V4.1 Flash since 14 Dec 2026 (`models.dev`; the Go console label still reads 1017); no AA, Vals or Arena row exists for 1214 yet, so every DeepSeek figure the router cites is the **1017** revision, kept as the nearest same-family measurement (older-revision numbers back no row or badge; Zen's `deepseek-v4.1-flash-free` twin still runs the 1017 build).

<br>

## 🔬 Built on evidence, not vibes

> **Evidence sets the direction and the equivalence band; the capability profile decides which evidence applies; efficiency breaks the ties capability leaves open. A leaderboard position on its own decides nothing.**

- **Benchmarks are bound to capabilities.** A pure-maths prompt gives Terminal-Bench a weight of zero.
- **Comparability first.** Benchmark, version, harness, tool access, scaffold *and* effort must match before two numbers are compared.
- **AA Intelligence Index v5 lives in its own column (v5.0.2, 24 Nov 2026; read 1 Dec 2026; USD/task in parentheses re-read 1 Dec — only Gemini 4 Argon moved).** Every v4.3.2 II / TB / USD-per-task figure stays **frozen**; the two versions are never compared. AA's data now carries Terminal-Bench 4.1 (same 66 tasks, updated verifiers, scores moved ≤ 3 points); the TB column stays 4.0, the version Vals' rows share; a 4.1 row is never a second measurement of a 4.0 row.
- **AA Elo intervals decide ties.** AA publishes an Elo interval per row; a gap that sits inside that interval is not a direction, however large it looks.
- **Independent sources set the direction.** Artificial Analysis, DeepSWE v1.1 (with error margins), Agent Arena, Vals, FrontierSWE v2, ARC-AGI, Gray Swan — compiled into [`skill/opencode-evidence.json`](skill/opencode-evidence.json). One vendor re-citing the same figure is one number, not two. Vendor-reported effort curves are used only to pick an effort rung, never a direction.
- **A direction needs two independent measurements that agree.** A single one decides only at `R = 3`.
- **No interpolation** between effort rungs, and `n/p` (not published) is an answer.
- **The aggregate index never sets a direction** — it only licenses the efficiency tie-break.

Raw numbers live in [`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md) and [`skill/reference.md`](skill/reference.md). They are audit data and are **never loaded to route**, which keeps the token cost of a routing call low.

<br>

## ✅ Validation

`evals/routing/evals.json` is a deterministic regression set — **84 prompts** — graded by a pure-regex grader (no LLM in the loop). It checks the Claude model and effort, **both OpenCode picks** (model, effort, order), which side holds the badge, a non-trivial `Evidence:` line, and required / forbidden text for the confidentiality default.

```bash
python evals/routing/grade_routing.py --selftest --results-dir /tmp/x   # goldens vs grader
python scripts/check_policy_sync.py      # SKILL.md rule blocks == evals/policy/routing_policy.json
python scripts/check_opencode_pool.py    # pool, Step 4-OC rows, badge cells, per-model variants, consensus top-4, PO1 order
python scripts/check_examples.py         # every worked example agrees with its golden
python scripts/check_readme_facts.py     # counts, pool size, iteration and tier tables in the docs match the data
python scripts/check_mirror_rules.py     # every SKILL.md rule id is carried or declared in the Turkish mirror (claude-ai/)
python scripts/check_antigravity.py      # Antigravity arm + the CF1 badge table: derived from the evidence, equal in SKILL.md, the mirror and §31
python scripts/derive_goldens.py --check # every golden's badge, Antigravity line and Evidence flags derive from its cf1 spec
```

These are exactly what [`checks.yml`](.github/workflows/checks.yml) runs on every push and pull request. To print the independent-evidence consensus per capability: `python scripts/derive_opencode_rows.py`.

**Where it stands (15 Dec 2026, iteration-59):** 15 Dec benchmark refresh: MLCR-AA re-read on the new scale for all three arms (old-scale rows `retired`), AA-Briefcase/GDPval Elo drift and precision updates applied, Arena Agent 12 Dec scores and cost p50 refresh the whole `tasks/mo` column (no tier flips; Kimi K3.1 Pro 40 tasks / 2.5% stays P), Vals TB 4.0 rows for GLM-5.4/MiniMax M4, ARC-AGI-2 wired into `deep-reasoning` CF1 where all three arms have router-rung rows (Arena Agent stays non-decisive: signed non-ratio score), AG2 figures corrected to evidence values; VR1 pair moves: long-context `DeepSeek · GLM-5.3-Flash` / `DeepSeek · Hy4`, knowledge-work right `DeepSeek · GLM-5.3`, deep-reasoning and science right `DeepSeek · Hy4`; badge cells changed: deep-reasoning `D=2 R≤2/R=3` → `AG › OC = › CL` (NC1 `D=2 R=3` → `OC = › AG › CL`), long-context `D=2 R=3` → `OC = › AG † › CL` and `D=3 R=3` → `AG † › OC † › CL`; 22 goldens re-derived (`evals/routing/results/iteration-59/coldrun-list.md`, cold run: Sonnet 5.5 pending, batched at the user's request); `SKILL.md` 78,404 bytes (ceiling 79,000). **iteration-58 (15 Dec 2026):** Added conservative subagent and Orchestrator suffixes (`SUB1`, `SUB3`, `SUB4`; `SUB2` parked for lack of independent evidence): `· subagents: Haiku 5.5 medium` (plus the auto `Subagents:` extras line advising per-call `model: haiku`) on `Sonnet 5.5`/`Opus 5.5` tasks at `D ≥ 2, R ≤ 2, W ≥ 2, C ≥ 2` on `agentic-code`/`long-context`/`research-synthesis` with a read-only exploration phase; `· Orchestrator: planner Neon high, executor Hydrogen high` on Antigravity for `opusplan` tasks (AG2 pick unchanged). **No badge or pair change** (`SUB4`); 5 existing goldens (`lc1`, `lc1tr`, `ctx1`, `np5`, `j1`) gain suffixes and 4 new evals (`sub1`, `sub1r3`, `sub1ed`, `sub3`, **84 total**) are added (`evals/routing/results/iteration-58/coldrun-list.md`, cold run pending); `SKILL.md` trimmed to 78,225 bytes (ceiling 79,000). **iteration-57 (15 Dec 2026):** Go has served DeepSeek V4.1 Flash **1214** since 14 Dec (`models.dev`; console label still 1017), while Zen's free twin `deepseek-v4.1-flash-free` stays on **1017**; no AA, Vals or Arena score exists for 1214 yet, so every DeepSeek figure stays labelled **1017** (no badge, pair or golden ranking change; 23 goldens line-wording only, script-checked), and `scripts/revision_watch.py` tracks 1214 measurements. **iteration-56 (10 Dec 2026):** Rule **OUT1** rewritten and moved to the top of `SKILL.md`: one code block, nothing before or after it, exactly one recommendation (the badge); no badge, pool or golden change. **iteration-55:** Rule **TL1** (`D = 3` trail guard) added: at `D = 3` (any `R`), a rated candidate with `perf < best / 1.5` cannot take the badge through the fixed order or a single-anchor tie (`D ≤ 2` and unrated arms unchanged). Three `D = 3, R ≤ 2` base cells flip OpenCode → Antigravity (`terminal-tool`, `doc-data-understanding`, `other`; all 29 remaining `D = 3` base and NC1 cells stay, including `knowledge-work` 0.781 and `workflow-automation` 0.762), and 3 goldens flip to `antigravity` (`c2`, `d1`, `v1`; `evals/routing/results/iteration-55/coldrun-list.md`, Sonnet 5.5 cold run pending). Rule **OUT1** ("nothing after the answer") added to Output format with a deterministic trailing-line check in `grade_routing.py`; `SKILL.md` trimmed to 78,026 bytes (ceiling 79,000). **iteration-51:** Rule **SX1** added — when the dominant capability is `agentic-code`, `terminal-tool` or `workflow-automation` (either tag, if two are dominant) and `D = 2`, the Claude line writes Sonnet 5.5 `xhigh` instead of `high` (Zapier AutomationBench 1.5.3 `pass^5`: Sonnet `High` 8 [USD 0.42] → `XHigh` 17 [USD 0.53] → `Max` 35 [USD 1.11]; AA TB 4.0: `high` 43.9 → `xhigh` 57.1; AA FrontierCode-AA 2.0: `high` 25.5 → `xhigh` 35.6; AA AutomationBench-AA: `high` 59.4 → `xhigh` 65.5; `max` stays out under Rule E1); every other tag at `D = 2`, `D ≤ 1`, `D = 3`, Haiku 5.5, Opus and M1 stay as they are. Four base badge cells (`agentic-code D=2 R≤2/R=3`, `terminal-tool D=2 R=3` moving to `CL †`, `workflow-automation D=2 R=3`), two NC1 cells (`agentic-code D=2 R=3` moving to `AG =`, `terminal-tool D=2 R=3`), and 14 goldens updated (`o3` and `np6` flip to `claude`; `evals/routing/results/iteration-51/coldrun-list.md`, Sonnet 5.5 cold run pending); `SKILL.md` 78,927 bytes (ceiling 79,000). **iteration-50:** second-source external rows wired into [`skill/opencode-evidence.json`](skill/opencode-evidence.json) (`external`) and [`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md) §32; **CF1** / **BD1** clean-lead rule is now pairwise (a clean lead requires ≥ 1.05× on ≥ 2 agreeing anchors rating both the winner and each rival); **Zapier AutomationBench 1.5.3 `pass^5`** is wired as the second `workflow-automation` anchor (`GLM-5.3-Flash` unrated, zero first-arm badge changes; second-stage `AG › CL` clean on `R ≤ 2`, NC1 updated); **ARC-AGI-2** Opus 5.5 refreshed rung-exact (`High` 93.33, `XHigh` 92.50 [D=3 anchor], `Max` 91.67; zero cell changes); live AA re-check (9 Dec) confirms Sonnet/Opus GDPval-AA v2.1 and AA-Briefcase v1.1 router-rung rows are unchanged (vendor claim unconfirmed); official Terminal-Bench 4.1 stays a within-arm sanity check (`vendor-agent` harness differs per arm, Claude at `max` only); 3 `Evidence:` wording goldens refreshed via `derive_goldens.py` (`m1`, `w1`, `ar1`, Sonnet 5.5 cold run pending); `SKILL.md` 78,381 bytes (ceiling 79,000). **iteration-49:** a single-anchor lead no longer takes the badge at `R ≤ 2` (**BD1** / **CF1** rewritten). A candidate takes the badge from the fixed order only on a **clean** lead (perf ≥ 1.05× every other AND at least two agreeing anchors with none led by another candidate by 1.05); a lead on one anchor, one evaluator or disagreeing anchors ties at `R ≤ 2` (fixed order OpenCode, Antigravity, Claude; `Evidence:` says `tie` and names any single-anchor leader in ≤ 12 words), while `R = 3` with a single unopposed measurement still decides (`low-confidence`, `†`). Because `R ≤ 2` and `R = 3` now diverge on single-anchor rows at `D = 3`, the badge table splits `D = 3` back into `D = 3, R ≤ 2` and `D = 3, R = 3` (40 cells: Antigravity 23, OpenCode 16, Claude 1 — vs 24 / 5 / 1 across 30 cells before; 15 / 15 / 0 across the 30 `R ≤ 2` and `D = 2, R = 3` cells); 16 goldens re-derived (`evals/routing/results/iteration-49/coldrun-list.md`, Sonnet 5.5 cold run pending); `SKILL.md` 77,902 bytes (ceiling 79,000). **iteration-48:** the router only recommends (Rule **AG1** rewritten) and Antigravity now matches the Claude line's depth classes (Rule **AG2**: `D ≤ 1` Hydrogen `low`, `D = 2` Hydrogen `high`, `D = 3` best of Carbon `high` and Neon `xhigh`, tie-break inside 1.05 by Google Agent Platform list price Hydrogen `$1.50/$7.50` < Neon `$3/$15` < Carbon `$4/$20` as cost-order signal only; `knowledge-work` `D = 2` moves to OpenCode `†`, `research-synthesis` `D = 2` gains `†` and `D = 3` moves to Carbon `high`). Each arm line is the most fit pick for its own arm, independent of the other two, and Rule CF1 compares those three fit lines. The Antigravity line always names the arm's best model and rung; where a gate fires — offensive security, biology-adjacent R&D, computer use, latency-bound work, a context over 512k, or `AG-OPT: unconfirmed` on confidential work — it adds `— not recommended: <true reason, ≤ 12 words>` ("no verified evidence" for an evidence gap, the real limit otherwise), and a line so marked cannot take the badge and leaves the CF1 comparison like a declining arm. Only TG1 (the work needs Claude-only means, e.g. fresh Claude subagents through the Agent tool) still prints `Antigravity: use Claude — <reason>`. 80 evals (7 new: `np1`–`np7`); the grader, `check_examples.py` and `check_antigravity.py` enforce the grammar. **iteration-47:** the badge is now **capability-first** (Rule **CF1**). The Claude line, the Antigravity line and OpenCode `#1` are compared on the row's own benchmark anchors at the rung each line runs (`scripts/derive_badges.py` derives every cell from the `claude`, `antigravity` and pool sections of `opencode-evidence.json`; the figures sit in `opencode-benchmarks.md` §31); a candidate leads at 1.05× the next, a lead on one anchor still decides and says `low-confidence`, within 1.05 is a `tie` that goes OpenCode, then Antigravity, then Claude, and a limit you state ("my Antigravity quota is used up") removes that arm. SM1 ("OpenCode unless Claude clears a serious margin") and AG3 are gone; MECH1, TG1 and the hard gates are unchanged, and every answer prints all four lines (only TG1 prints `use Claude` on the Antigravity line). `AG-OPT: confirmed` ships (you stated Antigravity data use is switched off); set it back to `unconfirmed` in `SKILL.md` to close the arm to confidential work. Because Gemini 4 Neon/Carbon lead most Artificial Analysis rows at the rungs the picker offers, most cells now read Antigravity first; Claude leads knowledge-work at `D = 3`, OpenCode leads long-context (no new-scale MLCR-AA row for the pool, so the cell is a tie) and the `D ≤ 1` tier. 73 evals (7 new: long-context tie, a stated Antigravity limit, knowledge-work at `D = 3`, each with a Turkish mirror); SKILL.md 76 KB, under the unchanged 79,000-byte ceiling. Before that — **iteration-46:** the third arm, Antigravity (Google AI Pro), with Rules AG1–AG3 (AG3 is superseded). **iteration-45:** the 8 Dec Go console is absorbed — GLM-5.4 and MiniMax M4 join as tier P (no Arena `tasks_mo` yet, so escalation-only and never emitted; the Arena rows decide whether MiniMax M4 clears the 2% ceiling), Step 5's cap is USD 60 for a limited time (still never selected), SubQ Savant 1.4 Free is never selected; the derived pairs and goldens do not move. Iteration-44 (3 Dec 2026): Rule VR1 (value-ratio selection) replaces the by-name premium tier — pairs come from `perf ÷ share_eff` over each row's anchors at a 2% share ceiling, so GLM-5.3 (share 0.65%) joins the routable tier and the premium five (Kimi K3, Kimi K3.1 Pro, Grok 4.7, Qwen3.8 Max, Qwen4 Max) are escalation-only; the pairs move to `DeepSeek V4.1 Flash · GLM-5.3-Flash` (agentic-code), `GLM-5.3-Flash · DeepSeek` (terminal-tool, own TB 4.0 anchors), `DeepSeek · MiMo-V2.6-Flash` (knowledge-work, doc-data), `GLM-5.3-Flash · DeepSeek` (workflow, long-context), `GLM-5.3-Flash · MiMo-V2.6-Flash` / `GLM-5.3-Flash · GLM-5.3` (research-synthesis) and `DeepSeek · GLM-5.3-Flash` / `Hy4 · DeepSeek` (science); Hy4 joins the factual-recall gate (hallucination 89.1%), `science` joins GM1, Argon's Go cap is USD 15 (142 requests per 5 h ≈ 23× a MiMo-V2.6-Pro request, ≈ 11 tasks/mo, console 3 Dec 2026), the free twins (`deepseek-v4.1-flash-free`, `mimo-v2.6-flash-free`) stand in for their paid twins while the offer lasts, and 22 goldens were re-derived. Before that — **iteration-43:** same-version evidence (AA v5.0.2), the approved Hy4 `high` rung rule, the split `agentic-code` / `terminal-tool` badge row and the `deep-reasoning` / `science` pairs to `Hy4 · DeepSeek V4.1 Flash`; cold run pending. Before that — **iteration-42:** console-limit fixes (Kimi K3.1 Pro cap USD 60; Kimi K2.7 Code left Go), the Argon 5-hour ratio (about 11×, 283 vs 3,260) and two clarity sentences; cold run (fresh Sonnet 5.5 agents, `evals/routing/results/iteration-42/`): first pass English 54/55 (`ar1` and `c2` now pass; `v1` open, a side effect of the new `c2` sentence) and Turkish 24/26 with the declared `/fast` lines; a third D3DIAG sentence (an environment-dependent reproduce-and-fix is `terminal-tool` alone) then re-ran the 14 affected evals (`results/iteration-42/narrowed-run/`): English 14/14 after one re-run (`v1` flipped between `D = 2` and `D = 3`), Turkish 12/13 (open: the declared `opusplan` omission `j1`); SKILL.md is 78,074 bytes; the benchmark refresh moves to iteration-43 (screenshots). Before that - iteration-41: a facts-only refresh; no rule logic, no rule id and no pair changed. All of the checks above pass; `--selftest` is **55/55**. What moved: DeepSeek's zero-retention agreement now runs to 31 Dec 2026 (Go also asks for the **Global** region for DeepSeek — a README note, not an output line); Gemini 4 Argon's half price ended 30 Nov (limit still USD 30, list prices, about 22 tasks a month); GLM-5.3's Go limit is USD 200 (155 tasks a month — still premium by name, the decision is the user's); the `tasks/mo` column was refreshed whole from the Agent Arena page of 22 Nov (Arena now scores on an index, so the Notes keep the dated 13 Nov scores); Opus 4.8's fast mode was removed on 30 Nov, so the `⚡ /fast` line is for Opus 5.5 and Fable 5.2 only and speaks in quota (usage credits, outside plan limits) instead of a price; the never-selected lists follow Go's and Zen's current catalogues. SKILL.md is 77,399 bytes (iteration-40: 77,400). Cold run (fresh Sonnet 5.5 agents, `evals/routing/results/iteration-41/`): English 54/55 (`ar1`, class A, fails twice, open since iteration-40), Turkish 24/26 with the declared `/fast` lines (open: `c2`, class A, and the declared `opusplan` omission `j1`). Open for the next refresh: re-base the Arena score anchor and AA's `II v5` column (now v5.0.2) in one pass. Before that — **iteration-40 (30 Nov 2026):** all of the checks above pass, including `check_readme_facts.py` and `check_mirror_rules.py`; `--selftest` is **55/55**. iteration-40 makes three changes. (A) Claude is a subscription, so Claude and OpenCode are never compared on price: "efficiency" between the arms means quota pressure (Claude's 5-hour and weekly windows against Go's one shared allowance) and the SM1 default, the roster's API list prices and the dollar figures in E1/E3/E8 are gone or relabelled as token proxies, and OpenCode-internal figures (limits, `tasks/mo`) stay. (B) The `agentic-code` / `terminal-tool` `#2` is re-derived head-to-head on the anchors that rate both models (saturated Terminal-Bench 2.1 no longer read, overlapping intervals tie): Hy4 stays `#1`, MiMo-V2.6-Pro, DeepSeek V4.1 Flash and GLM-5.3-Flash have no BD1 direction among them, so the cap-efficient DeepSeek takes `#2` — **the pair is now `Hy4 · DeepSeek V4.1 Flash`** (nine goldens re-derived). (C) A Claude-only gate (computer-use, TG1) fires when any phase of the work needs its means, even a small sub-phase such as preview-tool screenshots (`tg5` / `tg6`). SKILL.md is 77,400 bytes (iteration-39: 77,431). Cold run (fresh Sonnet 5.5 agents, `evals/routing/results/iteration-40/`): English 54/55 (`ar1`, class A, fails twice: a workflow design read as a second `deep-reasoning` tag), Turkish 25/26 with the declared `/fast` lines (open: the declared `opusplan` omission `j1`). iteration-39 was a clarity round and changes no behaviour, fact, price or limit: it names the one sentence that read two ways for `w3` (with NC1 at `R = 3` the badge rival is Argon `#1`, which has AA-Omniscience v1 rows only, so the cell reads OpenCode †), rewrites A1-OC's list as an override of the badge table (`p1`), removes a signal from the Turkish mirror's `agentic-code` row that SKILL.md never had, puts each Omniscience comparison on one version, and shrinks SKILL.md from 78,146 to 77,431 bytes. Cold run (fresh Sonnet 5.5 agents, `evals/routing/results/iteration-39/`): English 52/53 first pass, 53/53 after one re-run (`da1`, noise); Turkish 22/24 with the declared `/fast` lines (open: `c2`, a class-A finding that fails again, and the declared `opusplan` omission `j1`). Two findings are recorded for the 1 Dec refresh, not applied: AA-Omniscience v1.1 would reverse the MiMo-V2.6-Pro / GLM-5.3-Flash order at `R = 3`, and Sonnet 5.5's v1.1 figure has no row in the evidence file. iteration-38 added one Deciding gate and changed no routing fact: **TG1**, the Claude-only tool gate, closes the OpenCode arm when the work itself must run on Claude-only means — a cold eval run on fresh Claude Sonnet 5.5 subagents through the Agent tool, or a Claude Code-only mechanism the user names as the tool (`ultracode` runs, `/ultrareview`) — because Go serves exactly one Claude model, `claude-haiku-5-5` (the Go models endpoint, docs/go and models.dev agree, 19 Nov; docs/agents and docs/providers: a subagent runs on `provider/model`, so it can only use a model a configured provider serves). The row reads `OpenCode: use Claude — <reason, ≤ 25 words>`, no models even after a shortfall (A1-OC); the Claude line scores normally and takes the badge. Writing or debugging a file *about* Claude, asking which model, and models Go serves (Haiku 5.5) do not fire it; four evals pin the two sides (`tg1`–`tg4`) and no existing golden flips. Cold run (fresh Sonnet 5.5 agents, `evals/routing/results/iteration-38/`): English 52/53 (`w3` open, the iteration-37 Argon/badge ambiguity), Turkish 20/24 (the known `/fast` and `opusplan` omissions plus three open class-A findings: `w3`, `c2`, `p1`); two goldens (`tg3`, `tg4`) corrected from D=2 to D=1. iteration-37 changed two facts: the GLM free twin left Zen (FR1 names the one live twin) and Gemini 4 Argon's retention is 55 days, so the confidential default eliminates it and only NC1 returns it (four badge cells changed side, 15 goldens re-derived). iteration-36 realigned the Turkish mirror and added the rule-marker ledger; its full cold run passed 49/49 on the first pass. Details in [`evals/README.md`](evals/README.md).

### Known limits, stated plainly

- **The trigger eval is a proxy.** Nested `claude -p` can't authenticate in the build environment; run `evals/trigger/run_trigger.py` from a logged-in terminal for the real number.
- **The biology gate is fixed at `high` effort.** Its biology classifiers may block research tasks: on the first flagged request Claude Code moves the session to Opus 5, and later biology-flagged requests are refused. The gate does not take the D table's `xhigh`: Anthropic's vendor-reported table has Fable 5.2 at `high` matching Opus 5.5 at `max` on FrontierCode 2.0, and Fable draws on a separate weekly limit.
- **The 1000+ files gate uses the normal D rung.** It fixes Fable 5.2, not the effort: `xhigh` at D=3, `max` only under M1, `ultracode` over 30 minutes. It is a scale gate, not a classifier carve-out, so a mechanical 1000-file rename stays lower.
- **Prices, caps and retention terms are dated.** They are a snapshot (see each row's date) and OpenCode Go can change them — corrections with a primary source are the most valuable contribution.
- **The badge says which model is best, not which quota to spend.** Where the Antigravity or Claude line leads cleanly (two agreeing anchors, or a single unopposed anchor at `R = 3`), the badge goes there even if your OpenCode quota is fuller; say "my Claude limit is reached" (or Antigravity, or Go) and that arm leaves the comparison. Single-anchor leads at `R ≤ 2` tie to the fixed order (`OpenCode`, `Antigravity`, `Claude`); the derived table is one block in [`skill/SKILL.md`](skill/SKILL.md).
- **Only `SKILL.md` is the source of truth** for routing; the `claude-ai/` fallback is a hand-synced derivative.

<br>

## ❓ FAQ

### What is model-effort-router?
`model-effort-router` is a Claude skill that scores a task, checks independent benchmarks, and returns one Claude model × effort, one Antigravity Gemini 4 model and rung, and two ordered OpenCode Go picks — then marks one ecosystem ✅ RECOMMENDED AI. It never runs the task. Start with [What you get](#-what-you-get) and [Reading the answer](#-reading-the-answer).

### How do I install it in Claude Code or claude.ai?
Claude Code: run the one-liner in [Quick start](#-quick-start), or clone the repo and run `./install.sh` (`install.ps1` on Windows). claude.ai: turn on code execution, then upload the latest `model-secici.zip` under Settings → Custom Skills. Both routes, with a verify step, are in [Install](#-install).

### Does it run my task?
No. It only routes: it prints the model and effort to use, and you run the task yourself in Claude, Antigravity or OpenCode. See [Reading the answer](#-reading-the-answer).

### Does it need an API key?
No. The skill is a folder of text and JSON files — no Python, Node or API key. An OpenCode Go plan is optional and only needed if you want to act on the `OpenCode:` line; see [Before you start](#before-you-start).

### How is the ✅ RECOMMENDED AI badge decided?
Rule CF1 compares the Claude line, the Antigravity line and OpenCode `#1` on the task's own anchors at the rung each line runs. A clean lead needs performance ≥ 1.05× every rival on at least two agreeing anchors with none opposing; anything else is a tie that goes OpenCode, then Antigravity, then Claude — see [How it decides](#-how-it-decides).

### Which models does it cover?
Six Claude models (Haiku 5.5, Sonnet 5.5, Opus 5.5, Opus 4.8, Fable 5.2, Mythos 5.2), 23 rated OpenCode Go models in tiers, and Gemini 4 Neon / Carbon / Hydrogen on Antigravity. The full list is in [The model pool](#-the-model-pool).

### How does it protect the Claude 5-hour window and the OpenCode Go allowance?
It picks the best-fit model for this prompt on each arm, compared on independent benchmarks; inside each arm it starts from the lowest-quota model × effort that stays on the task's capability frontier, and keeps premium models as escalation only. Go's paid models share one allowance, so switching models does not refill it; say a limit is reached and that arm leaves the comparison. See [What you get](#-what-you-get) and [Writing a good prompt](#writing-a-good-prompt).

### My chat adds its own recommendation after the router's answer. What do I do?
The badge is the router's recommendation, and chat models sometimes add a comment of their own. Add this sentence to your claude.ai **Settings → Preferences** (or Project instructions): *"After a model-secici answer, add no comment, advice or summary; reply with the code block only and never recommend a different model."* If a contradiction repeats, report it as an issue with a screenshot.

### Does it recommend subagents or the Orchestrator?
Yes, as optional quota/mechanism suffixes inside the existing lines — never as a quality claim, because no independent measurement of main-plus-cheaper-subagent or Orchestrator pairs exists. When Claude is Sonnet 5.5 or Opus 5.5 (`D >= 2`, `R <= 2`, `W >= 2`, `C >= 2`) on `agentic-code`, `long-context` or `research-synthesis` with a read-only exploration phase, it appends ` · subagents: Haiku 5.5 medium` and an auto `Subagents:` line advising per-call `model: haiku` instead of `CLAUDE_CODE_SUBAGENT_MODEL` (edits, diagnosis, verification and judgement stay on the main model). When a task routes to `opusplan`, the Antigravity line appends ` · Orchestrator: planner Neon high, executor Hydrogen high` (documented single-agent handoff defaults in Settings > Models > Orchestrator, not parallel) without changing the AG2 model or rung. Rule SUB4 bars both suffixes from affecting CF1 perf, ties, the badge or `Evidence:`, and Opus-plus-Sonnet fan-out (`SUB2`) remains parked until independent benchmarks exist.

### How current is the benchmark data?
The routing policy is **iteration-59** (15 Dec 2026), and the AA Intelligence Index column is **v5.0.2** (24 Nov 2026, read 1 Dec 2026); prices, caps and retention terms are dated per row. See [Built on evidence, not vibes](#-built-on-evidence-not-vibes).

<br>

## 🗂 Repository map

```text
skill/                       The skill itself — only SKILL.md is read when routing
  SKILL.md                   Routing rules (the single source of truth)
  opencode-benchmarks.md     OpenCode evidence, per model, with sources
  opencode-evidence.json     Machine-readable evidence the checks derive from
  reference.md               Claude prices, limits, benchmark notes (audit data)
evals/                       Regression set, grader, policy mirror, recent run history
scripts/                     Consistency checks and evidence tooling
docs/                        How it works, assets, launch notes
dist/model-secici.zip        Ready-to-upload claude.ai skill (built at release time, not committed)
claude-ai/                   Plain-text fallback when code execution is off
install.sh · install.ps1     One-command installs for Claude Code
.github/workflows/          CI: the checks above on every push and pull request
CHANGELOG.md                 Every policy iteration, newest first
```

## 🤝 Contributing

Corrections to model specs, prices, caps, retention terms, effort defaults or **benchmark records** are very welcome — cite the primary source and put the harness, effort and date next to the number. Rule changes must keep the checks above green. See **[CONTRIBUTING.md](CONTRIBUTING.md)**.

## 📄 License

MIT — see [LICENSE](LICENSE).

<div align="center">
<br>

*Routes three AI subscriptions by capability and protects each one's limits.*

</div>
