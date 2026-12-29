# OpenCode Go evidence — iteration-23 (updated through iteration-33; §17–§19 are the 17 November 2026 update; §26 is the 1 December 2026 refresh; §28 is the 8 December 2026 console update)

> **Cleanup note.** This file still names `skill/benchmarks.json`, `skill/benchmark_frontiers.json` and the compile / validate / test / ablate scripts of the Codex-era benchmark pipeline. They were removed from the tree after iteration-25 (last present at commit `7c24c81`, e.g. `git show 7c24c81:skill/benchmarks.json`). The router never read them.

**Audit data for the OpenCode arm of `SKILL.md`. Never load this to route a prompt;
every rule needed is in `SKILL.md`.** Verified **6 October 2026** (§11, Claude Haiku 5.5: **8 October 2026**). Everything below
was fetched in this pass from the sources in §8; anything not fetched is marked
`n/p` (not published / not retrieved) and was **not** filled in from memory.

## 1. The plan and what "cap" means

Source: `opencode.ai/docs/go/`.

- **Go = USD 10/month, Go Plus = USD 40/month.** The user is on Go.
- **Superseded (17 Nov 2026, §18.1 / §19):** the allowance is now **shared** by every paid model and each model's
  limit is a weight on it. The 6 Oct reading is kept, dated:
- Limits are **per model**, not shared: *"5-hour — 20% of the monthly limit; weekly —
  50%; monthly — 100%"*. The Monthly limit column is the maximum dollar amount that
  can be spent on that one model per month. So a USD 15 model allows USD 3 per
  5 hours and USD 7.50 per week; a USD 60 model allows USD 12 / USD 30.
- Model ids are `opencode-go/<model-id>` (e.g. `opencode-go/kimi-k3`).
- Page lists **31 models** (30 on 6 Oct + **Claude Haiku 5.5**, added 7 Oct). The 16 rated models are in §2 and §11; the other 15 are in §7.
- **Training (page text):** prompts are not used for training on paid Go models
  except **Muse Spark 1.3 / 1.2 Contributor: prompts and completions may be used
  to train future Meta models** ("heavily discounted token pricing"), tier
  geo-restricted by Meta policy. (Prompt-storage duration periods were removed from
  the router in iteration-62.)
- **Peak pricing (DeepSeek only):** Mon–Fri 01:00–04:00 and 06:00–10:00 UTC = 04–07
  and 09–13 Turkish time; double price.
- **Context-tiered pricing:** Qwen3.7 Plus > 256K, Grok > 200K, GPT 6 Luna > 272K.
- The Go page says **nothing** about effort variants, and OpenCode's docs give no per-model
  list. The authoritative list is the model catalogue OpenCode reads, **models.dev**
  (`providers/opencode-go/models/<id>.toml`, dev branch, read 6 Oct 2026) — see §4.

## 2. The 15 original main models (Claude Haiku 5.5 is the 16th — §11)

AA = Artificial Analysis Intelligence Index **v4.3.2**, "Max" unless stated. All
benchmark columns are **AA same-page comparison values** (`artificialanalysis.ai/
models/comparisons/<model>-vs-<model>`), so they share one harness and one scale.

| Model | II | TB 4.0 | GDPval-AA | Briefcase | AutoBench | SciCode | HLE | GDP.pdf | CritPt | Omniscience | AA-LCR |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **MiMo-V2.6-Pro** | 46 | 35 | 1686 | 1516 | 59 | 61 | 49 | 19 | 27 | 8 | 86 |
| **GLM-5.3** (Max) | 45 | **42** | 1653 | 1510 | 62 | 59 | 42 | 11 | 19 | 14 | 80 |
| **Kimi K3** (Max) | 44 | 13 | 1537 | 1501 | 58 | 59 | 47 | 22 | 23 | 20 | **89** |
| **Grok 4.7** (xhigh) | 46 | 26 | **1715** | **1644** | 66 | 57 | 43 | 20 | 18 | **32** | 77 |
| **Muse Spark 1.3** (Max) | **48** | 33 | 1684 | 1583 | 58 | 59 | 49 | **27** | 25 | 25 | 83 |
| **GLM-5.3-Flash** | 42 | 33 | 1647 | 1454 | 60 | 52 | 40 | 15 | 15 | 7 | 80 |
| **MiMo-V2.6-Flash** | 38 | 23 | 1611 | 1495 | 64 | 51 | 35 | 9 | 12 | −13 | 74 |
| **DeepSeek V4.1 Flash** (Max) | 39 | 27 | 1600 | 1420 | **69** | 52 | 39 | 13 | 14 | −5 | 84 |
| **GPT 6 Luna** (Max) | 38 | 13 | 1437 | 1336 | 53 | 55 | 39 | 23 | 19 | 1 | 83 |
| Qwen3.8 Flash (all cells n/p — the rows under this name are 'Qwen3.8-Flash-Next', a different model) | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p | n/p |
| **Qwen3.8 Max** (0902) | 45 | 39 | 1671 | 1621 | 56 | 52 | 43 | 23 | 18 | 12 | 80 |
| DeepSeek V4 Pro 0813 (Max) | 36 | 14 | 1455 | 1256 | 57 | 51 | 41 | 11 | 18 | 1 | 80 |
| MiniMax M3 | 29 | 2 | 1245 | 1091 | 21 | 47 | 39 | 10 | 4 | 1 | 83 |
| Kimi K2.7 Code | 26 | 1 | 1040 | 859 | 24 | 48 | 35 | 11 | 10 | −10 | 79 |
| Qwen3.7 Plus | 25 | 1 | 770 | 915 | 17 | 46 | 36 | 12 | 9 | 1 | 73 |

**Claude, same pages (Max):** Opus 5.5 — II 58, TB 60, GDPval 1866, Briefcase 1807,
AutoBench 70, SciCode 67, HLE 61, GDP.pdf 26, CritPt 32, Omniscience 46, LCR 85.
Sonnet 5.5 — II 56, TB 64, GDPval 1839, Briefcase 1823, AutoBench 72, SciCode 61,
HLE 55, GDP.pdf 26, CritPt 31, Omniscience 32, LCR 83.

Cost, tokens, speed (same pages):

| Model | cost/task | out tok/task | reasoning tok/task | tok/s | TTFT | Go price in/out | cap | ≈5-h out tokens |
|---|---|---|---|---|---|---|---|---|
| MiMo-V2.6-Pro | $0.13 | 64k | 38k | 45 | 4.75 s | 0.435 / 0.87 | $15 | 3.4M |
| GLM-5.3 (Max) | $2.01 | 71k | 49k | 75 | 2.84 s | 1.40 / 4.40 | $15 | 0.7M |
| GLM-5.3 (Low) | $0.85 | 88M tok total (vs 210M at Max) | — | 82 | — | same | $15 | — |
| Kimi K3 (Max) | $2.00 | 48k | 32k | 52 | 4.33 s | 3.00 / 15.00 | $15 | 0.2M |
| Kimi K3 (Low) | $1.15 | 22M tok total (vs 160M) | — | 57 | 3.36 s | same | $15 | — |
| Grok 4.7 | $3.74 | 81k | 59k | 92 | 48.1 s | 2–4 / 6–12 | $15 | 0.5M |
| Muse Spark 1.3 | $1.60 (AA price 1.25/4.25) | 60k | 34k | 187 | 39.9 s | 0.10 / 0.20 | $60 | 60M |
| GLM-5.3-Flash | $0.25 | 69k | 47k | 53 | 3.33 s | 0.15 / 0.50 | $60 | 24M |
| MiMo-V2.6-Flash | $0.06 | 78k | 58k | 62 | 4.21 s | 0.14 / 0.28 | $60 | 43M |
| DeepSeek V4.1 Flash | $0.27 | 89k | 63k | **222** | **1.08 s** | 0.15–0.30 / 0.60–1.20 | $60 | 20M / 10M peak |
| GPT 6 Luna | $0.07 | 50k | 39k | 147 | 96 s | 0.10–0.20 / 0.50–0.75 | $15 | 6M |
| Qwen3.8 Flash | n/p (AA row is -Next) | — | — | — | — | 0.15 / 0.47 | $30 | 12.8M |
| Qwen3.8 Max | $5.41 | 108k | 71k | 37 | 2.68 s | 2.00 / 6.00 | $15 | 0.5M |
| DeepSeek V4 Pro | $0.67 | 55k | 38k | 99 | 1.67 s | 0.66–1.32 / 1.98–3.96 | $15 | 1.5M |
| MiniMax M3 | $0.51 | 48k | 22k | 103 | 2.05 s | 0.30 / 1.20 | $60 | 10M |
| Kimi K2.7 Code | $0.54 | 30k | 19k | 76 | 2.80 s | 0.95 / 4.00 | $60 | 3M |
| Qwen3.7 Plus | $0.22 | 36k | 25k | 56 | 2.25 s | 0.40–1.20 / 1.60–4.80 | $60 | 7.5M |
| *Opus 5.5 (max)* | *$5.98* | *119k* | — | *97* | *716 s* | — | — | — |
| *Sonnet 5.5 (max)* | *$7.67* | *197k* | *147k* | *128* | *442 s* | — | — | — |

`≈5-h out tokens` = 0.2 × cap ÷ output price, ignoring input and cached-read cost —
an **upper bound**, useful only to rank cap pressure. Real agent sessions are
input-dominated, where MiMo's USD 0.0036 cached read is the standout.

Context windows: MiMo-V2.6-Pro 1M · GLM-5.3 1M · Kimi K3 1M · **Grok 4.7 500k** ·
Muse Spark 1.3 1M · GLM-5.3-Flash 1M · DeepSeek V4.1 Flash 1M · GPT 6 Luna 1M ·
**Qwen3.8 Flash 1M** (Go catalogue; AA's 'Qwen3.8-Flash-Next' shows 256k — a different model) · Qwen3.8 Max 984k · DeepSeek V4 Pro 1M · MiniMax M3 1M ·
Kimi K2.7 Code `n/p` · MiMo-V2.6-Flash **1M** (AA) · Qwen3.7 Plus ≥ 256k (tier boundary).

Input modalities (AA): **text-only GLM-5.3**; text+image Kimi K3, GLM-5.3-Flash,
Grok 4.7, GPT 6 Luna, Qwen3.8 Max; text+image+video Qwen3.8 Flash, MiniMax M3, Muse
Spark 1.3; MiMo-V2.6-Pro takes text, image, speech and video. Only *DeepSeek V4 Flash
Vision Exp* is marked vision on the Go page. MiMo-V2.6-Flash takes text+image (AA).

## 3. Findings from the AA-only pass (**superseded in part by §10** — read §10 first)

1. **MiMo-V2.6-Pro dominates the pool on the index per dollar** (46 @ $0.13; the next
   cheapest 40+ model is Qwen3.8 Flash at $0.37). It also tops HLE (49, tied with Muse
   Spark), CritPt (27) and SciCode (61).
2. **GLM-5.3 is the strongest measured coder: TB 4.0 42** — ahead of Qwen3.8 Max 39,
   MiMo-V2.6-Pro 35 and everything else. The draft's claim that Grok 4.7 has "the
   strongest independent coding-agent numbers" does not hold on AA's TB 4.0
   (Grok 26, below DeepSeek V4.1 Flash 27); Grok's 56.3 is a Coding Agent Index
   figure with its own harness.
3. **Kimi K3 is not the knowledge-work model.** It is *last* of the main group on
   GDPval-AA (1537) and AA-Briefcase (1501). Its strengths are AA-LCR (89),
   AA-Omniscience (20, third after Grok and Muse) and GDP.pdf (22). Its TB 4.0 is 13.
4. **Grok 4.7 leads knowledge-work** (GDPval-AA 1715, Briefcase 1644, AutomationBench
   66, Omniscience 32) but sits above the VR1 share ceiling (cap USD 15, ~4 tasks/mo).
5. **DeepSeek V4.1 Flash has the pool's best AutomationBench-AA (69)** — one point under
   Opus 5.5's 70 — on a USD 60 cap at USD 0.27/task, and is by far the fastest
   (222 tok/s, TTFT 1.08 s).
6. **GLM-5.3-Flash is the best cheap coder**: TB 33 vs MiMo-V2.6-Pro's 35, II 42, on a
   USD 60 cap at $0.25/task, with image input and a 1M window.
7. **Muse Spark 1.3 is the highest index (48)** at ~USD 0.10 per task on Go prices
   with a USD 60 cap — and trains on prompts, so it is NC1-only.
8. **Four of the 15 are dominated** (DeepSeek V4 Pro, MiniMax M3, Kimi K2.7 Code,
   Qwen3.7 Plus — the last three have TB 1–2). They are rated and kept in the pool
   because the user asked for 15 main models; no routing row emits them.
9. **Low rungs are dominated by Flash models:** GLM-5.3 Low 34 @ $0.85 (cap 15) <
   GLM-5.3-Flash 42 @ $0.25 (cap 60); Kimi K3 Low 30 @ $1.15 < MiMo-V2.6-Flash 38 @
   $0.06. So the Pro-tier models are only ever emitted at `max`.
10. **Claude vs OpenCode, one scale:** Claude leads TB 4.0 by 18–29 points (Sonnet 5.5
    64, Opus 5.5 60 vs 42/39/35/…), GDPval-AA by 150–180, Briefcase by 160–290, HLE by 6–14,
    CritPt by 4–5, Omniscience by 12+ (vs Kimi/MiMo), AutomationBench by 1–3 vs DeepSeek
    V4.1 Flash; **open models lead or tie AA-LCR** (Kimi 89, MiMo 86 vs 85/83) and tie
    SciCode (MiMo 61 = Sonnet 61).

## 4. Effort evidence and the variants OpenCode actually offers

### 4a. Variants (models.dev, `providers/opencode-go/models/*.toml`, read 6 Oct 2026)

| Model | `reasoning_options` | Note |
|---|---|---|
| GLM-5.3 · GLM-5.3-Flash | effort `low` `high` `max` | Z.ai: thinking cannot be disabled; server default `max` |
| DeepSeek V4.1 Flash | effort `low` `high` `max` | DeepSeek API: default `high`; `none` (non-thinking) exists in the API but not as an OpenCode variant |
| DeepSeek V4 Pro | effort `high` `max` | |
| Kimi K3 | effort `max` **only** | Moonshot's API has `low`/`high`/`max` (default `max`) but OpenCode lists only `max` |
| MiMo-V2.6-Pro · MiMo-V2.6-Flash | **`[]` — none** | Xiaomi docs: only `thinking.type` enabled/disabled, on by default. A pull request (anomalyco/models.dev #7680) proposing `none/low/medium/high` was flagged by a review bot as unsupported by Xiaomi's docs; its probe showed `xhigh`/`max` → HTTP 400 |
| Grok 4.7 | effort `low` `medium` `high` `xhigh` | xAI default `high` |
| Qwen3.8 Flash · Qwen3.8 Max | toggle · effort `low` `medium` `xhigh` · token budget (≤ 262,144) | API default `xhigh`; `low` ≈ 4,096-token cap, `medium` ≈ 16,384 |
| GPT 6 Luna | effort `none` `low` `medium` `high` `xhigh` `max` | |
| Muse Spark 1.3 Contributor | effort `minimal` `low` `medium` `high` `xhigh` | capability metadata copied from Muse Spark 1.2 "pending public 1.3 specifications" |

Independent confirmation that OpenCode-Go rejects `medium`/`xhigh` on the `low`/`high`/`max`
models: pingdotgg/t3code #15645 (*"Variant unavailable for opencode-go/deepseek-v4.1-flash:
medium"*) and NousResearch/hermes-agent #107495. Caveat: the dev branch may be newer or older
than the OpenCode build in use — if `variant_cycle` shows a different list, trust it.

### 4b. Measured rungs (AA, v4.3.2)

| Model | Rung | II | cost/task | tokens (index run) |
|---|---|---|---|---|
| GLM-5.3 | Max | 45 | $2.01 | 210M out (verbose) |
| GLM-5.3 | Low | 34 | $0.85 | 88M |
| Kimi K3 | Max | 44 | $2.00 | 160M |
| Kimi K3 | Low | 30 (Coding Index 72.0, GPQA 84.2 vs 93.5 at max) | $1.15 | 22M |
| Grok 4.7 | xhigh | 46 | $3.74 | 240M |
| DeepSeek V4.1 Flash | Max | 39 (AutoBench 69, TB 27, HLE 39, LCR 84) | $0.27 | 250M · 89k/task |
| **DeepSeek V4.1 Flash** | **Non-reasoning** | **25** (AutoBench 48, TB 6, HLE 11, LCR 55) | **$0.15** | 45M · 34k/task |
| MiMo-V2.6-Pro | single reasoning version (AA: "a non-reasoning variant may also exist") | 46 | $0.13 | 140M |
| GLM-5.3-Flash · MiMo-V2.6-Flash | reasoning version, rung unlabelled | 42 · 38 | $0.25 · $0.06 | 180M · — |
| GPT 6 Luna | Max | 38 | $0.07 | — |

No AA `high` rung exists for any open model, and no AA `low` rung for any Flash model (the
`…-low` / `…-high` / `…-max` slugs for GLM-5.3-Flash and DeepSeek V4.1 Flash return 404).

### 4c. Vendor rung curves (own-model, tier C — they choose a rung, never a cross-ecosystem direction)

- **DeepSeek V4.1 Flash** (arXiv 2609.19969, §5.1.4 / §5.3.2 / Table 2, Fig. 9–12): API tiers
  `low` = effort 50, `high` = 75, `max` = 100. Effort 25 → 100 lifts the average Pass@1 of eight
  reasoning benchmarks **67.1 → 76.3**, DeepSWE v1.1 **66.0 → 74.2** and Terminal-Bench 2.1
  **82.4 → 90.6** for ~2.5× the output tokens. *"The gains are front-loaded: the 60–80 range already
  recovers most of the accuracy of the maximum setting at less than half of its token budget,
  whereas the final step to effort 100 lengthens agent trajectories by 1.6–1.8× for only marginal
  improvements. The maximum tier is thus best reserved for the most challenging tasks."* AIME 2026
  4.6k → 11.4k tokens, MathArena Apex 29.1k → 86.1k. Every model-card table is at effort 100.
- **GLM-5.3** (Z.ai private Code Bench, via explainx.ai and atoms.dev; not reproducible): `max`
  **34.5%** at ~75k output tokens, `high` **31.4%** at ~50k, GLM-5.2 `max` 23.4% at ~96k, Claude
  Opus 4.8 29.5% at ~120k. No `low` figure published.
- **Kimi K3 `low`:** GPQA Diamond 84.2% vs 93.5% at `max`; AA Intelligence Index 30 vs 44.
- **MiMo-V2.6-Flash:** a third-party gateway test found the three effort values spanned 17
  reasoning tokens — they do nothing, which is consistent with models.dev listing no variants.
- **Qwen3.8:** `low`/`medium`/`xhigh` are token caps (4,096 / 16,384 / unbounded); `high`,
  `xhigh` and `max` all behave as unbounded.

→ Router rule E7: **DeepSeek V4.1 Flash takes `high` at `D=2` and `max` at `D≥3`** (the `high` rung
is DeepSeek's own effort curve plus its API default, not an independent AA figure); **GLM-5.3 and
GLM-5.3-Flash stay `low`/`max`** because AA has only `low`/`max` for GLM-5.3 and one unlabelled rung for
GLM-5.3-Flash; every other pool model has a single rung to write. Claude's own curve (Opus 5.5:
low 42 @ $0.55 · medium 51 @ $1.34 · high 54 @ $1.82 · xhigh 56 @ $3.46 · max 58 @ $5.98;
Sonnet 5.5 max 56 @ $7.60) is from the iteration-19 pass and is unchanged.

## 5. Claude Code harness context (not admissible under BD1)

AA **Coding Agent Index** — a harness × model aggregate of **DeepSWE v1.1 (113 tasks),
Terminal-Bench 4.0 (66 tasks) and SWE-Atlas-QnA (124 tasks)**; AA's own page shows
"14 of 31 models" and the table is not public. The mirror `benchlm.ai/benchmarks/
aacodingagents` (captured 2026-10-05, tier B) lists: Claude Code · Sonnet 5.5 (max)
**68.4** · Claude Code · Opus 5.5 (max) **66.0** · Grok Build · Grok 4.7 **56.3** ·
**OpenCode · GLM-5.3 53.6** · Kimi Code CLI · Kimi K3 51.9 · Claude Code · Qwen3.8 Max
43.3 · Codex · DeepSeek V4 Pro 43.1 · Grok 4.6 47.0 · Codex · DeepSeek V4 Flash 38.7.
MiMo-V2.6-Pro has **no entry**. Because the index contains TB 4.0 it is not a second,
independent measurement. A 66-task TB 4.0 implies a binomial 95% interval of about
±16–17 points on a difference of two pass rates near 50% — Sonnet 5.5 vs GLM-5.3
(22 points) would clear it, Opus 5.5 vs GLM-5.3 (18) only just. **That inference is
not applied** (it assumes the index's TB 4.0 is the same 66-task set, unverified, and
AA publishes no interval); see SKILL.md §5b.

The mirror's separate "AA Agentic Index" (Fable 5.1 58 · Opus 5 56.2 · Muse 55.7 ·
GLM-5.3 53.4 · Grok 4.6 53.4 · Kimi K3 50.6 · DeepSeek V4 Pro 49.6 · MiMo-V2.5-Pro
22.7) is "display-only", has no stated composition, and is an aggregate → not used.

## 6. Name mapping and caveats

- **"Qwen3.8 Flash" (Go) is NOT "Qwen3.8-Flash-Next" (AA/Arena)** — resolved in
  iteration-27 Stage 2: Go's served `qwen3.8-flash` (closed weights, 1M context, USD 0.15 /
  0.47) and the open-weights 256k "Qwen3.8-Flash-Next" (AA model page /models/qwen3-8-flash-next:
  Qwen Community License 1.0, 180B total / 6B active) are different models; models.dev carries
  both canonical ids (`alibaba/qwen3.8-flash` 1,000,000 ctx vs `alibaba/qwen3.8-flash-next`
  262,144 ctx). Neither AA (leaderboards/models, Briefcase, GDPval) nor Arena (Agent,
  Code/WebDev) has a row for a plain "Qwen3.8 Flash", so every Qwen3.8 Flash benchmark cell is
  `n/p` and the model is never selected. The old price/release match was an inference,
  contradicted by name, weights and context window.
- **"DeepSeek V4 Pro" (Go) = "DeepSeek V4 Pro 0813"** (AA, Aug 2026, 1.6T MoE, MIT).
- **"Qwen3.8 Max" (Go) = "Qwen3.8 Max (0902)"** (AA); the Agentic Index mirror lists a
  *Preview* — not used.
- MiMo-V2.6-Pro AA index spread by provider is not retrieved; first-party Xiaomi API.
- Muse Spark 1.3: AA prices (USD 1.25 / 4.25) are *not* Go prices (USD 0.10 / 0.20).

## 7. The 15 models outside the main pool

| Model | Why excluded |
|---|---|
| Grok 4.6, GPT 5.6 Luna, GLM-5.2, Kimi K2.6, MiMo-V2.5, MiMo-V2.5-Pro, Muse Spark 1.2, MiniMax M2.7, DeepSeek V4 Flash | superseded by a listed successor generation (no independent data gathered for the old ones) |
| DeepSeek V4 Flash Vision Exp | experimental vision variant (AA V4 Flash Vision 35) |
| Hy4 Preview, LongCat 2.5 Preview Free | preview / free-unlimited, unmeasured |
| LongCat-2.0 | AA 19 (USD 0.06/task) — dominated by every Flash model |
| Hy3 | AA 25 (USD 0.07/task), 256k, July 2026 |
| Space Bunny | no AA entry (only an alpha-era AI Benchy score of 7.0/10) |

## 8. Sources (all fetched 6 Oct 2026)

- `opencode.ai/docs/go/` — plan, caps, model table, training flags, peak hours, ids.
- `opencode.ai/docs/models/` — variants and `variant_cycle`.
- AA same-page comparisons: `/models/comparisons/mimo-v2-6-pro-vs-{glm-5-3,
  kimi-k3, grok-4-7, deepseek-v4-1-flash, gpt-6-luna, qwen3-8-max, muse-spark-1-3,
  glm-5-3-flash, mimo-v2-6-flash, minimax-m3, kimi-k2-7-code, qwen3-7-plus,
  deepseek-v4-pro, qwen3-8-flash-next}` and
  `/models/comparisons/claude-{opus,sonnet}-5-5-vs-mimo-v2-6-pro`.
- AA model pages: `kimi-k3`, `kimi-k3-low`, `glm-5-3-flash`, `qwen3-8-flash-next`, `hy3`,
  `mimo-v2-6-pro`, earlier `glm-5-3`, `glm-5-3-low`, `deepseek-v4-1-flash`, `longcat-2-0`,
  `muse-spark-1-3`.
- AA Coding Agent Index description (`/agents/coding-agents`) and the
  `benchlm.ai/benchmarks/aacodingagents` + `/aaagenticindex` mirrors (tier B).
- `kingy.ai` GLM-5.3 / Kimi K3 / DeepSeek V4 Pro comparison — **vendor tables, not used**.

## 9. Not found / not done

- AA's own TB 4.0 evaluation page (404) → no published interval, no task count for the
  Intelligence Index's TB 4.0 run, no trial count.
- No OSWorld row for any pool model → computer-use is gated.
- No independent offensive-security row for any open model → gated.
- MiMo-V2.6-Pro on the Coding Agent Index; an AA `high` rung for any open model; an AA `low`
  rung for GLM-5.3-Flash / DeepSeek V4.1 Flash / MiMo-V2.6 (no page exists); the zentor.ai
  GLM-5.3 effort article (a TLS-intercepting proxy blocked the fetch — its Code Bench numbers
  were confirmed on two other sites instead).
- The cold-agent routing eval and the trigger eval have **not** been run for
  iteration-21 (they need live agents).

## 10. Multi-source re-analysis (6 Oct 2026) — supersedes the AA-only conclusions

§1–§9 used one independent evaluator (Artificial Analysis). That under-weighted several
models, so every routable model was re-checked against every independent source that
publishes it. **Machine-readable evidence: `opencode-evidence.json`; consensus:
`python scripts/derive_opencode_rows.py`** (mean percentile rank over ≥ 2 independent anchors
per capability; `scripts/check_opencode_pool.py` fails if a routing row emits a model outside
the top 4 of that consensus).

### 10a. Sources added
- **DeepSWE v1.1 (Mercor/Datacurve)** via `benchlm.ai/benchmarks/mercordeepswe11` — 47
  configurations, **published error margins ±6.3 to ±8.8**: Opus 5.5 72.3 ±7.3 · DeepSeek
  V4.1 Flash 71.7 ±6.3 · Sonnet 5.5 70.5 ±7.7 · GLM-5.3 70.5 ±6.3 · GPT 6 Luna 67.0 · Kimi
  K3 66.4 ±8.8 · DeepSeek V4 Pro 56.3 · Qwen3.8 Max 53.1 · Kimi K2.7 Code 30.1 · MiniMax M3
  9.1. **MiMo-V2.6-Pro, Muse Spark 1.3, GLM-5.3-Flash and Qwen3.8 Flash are not on it**
  (vendor-reported only: MiMo 71.9, Muse 75.4). Every pair within ~±7 is a *tie* — the first
  published interval this router has been able to use.
- **Arena** (`arena.ai/leaderboard/{agent,code,text}`, Oct 1–2): Agent Arena (millions of real
  long-horizon agent tasks; net outcome vs the average model), Code Arena WebDev, Text Arena.
- **Vals AI** rows via benchlm (Terminal-Bench 2.1, SWE-bench, LiveCodeBench, MMLU-Pro, GPQA) and
  further AA components not used before (MLCR-AA, ITBench, EnterpriseOps-Gym, Tau3 Banking,
  AnalystAgent, Harvey LAB, MMMU-Pro), ARC-AGI, FrontierSWE v2, CursorBench 4.0, Gray Swan IPI.
- **OpenCode usage** (`opencode.ai/data`): 7-day tokens — Muse Spark 1.3 #2 (32T), **DeepSeek V4.1
  Flash #3 (32T)**, MiMo-V2.6-Flash #4 (9.4T), GLM-5.3-Flash #8, GPT 6 Luna #13, DeepSeek V4 Pro
  #14, MiMo-V2.6-Pro #15 (439B), MiniMax M3 #18; Kimi K3, Grok 4.7, Qwen3.8 outside the top 18.
  Two-month repeat usage: MiMo-V2.6-Pro 59.3% (60K users), GLM-5.3 52.3% (341K). Usage follows
  price and caps as much as quality — a popularity signal, not a capability one.
- `benchlm.ai` per-model pages carry **Independent / Self-reported provenance** per row; only
  independent rows enter the evidence file.

### 10b. What changed
1. **DeepSeek V4.1 Flash is the best coding consensus of the pool**, not a weak model: DeepSWE
   71.7 ±6.3 (a tie with Opus 5.5 / Sonnet 5.5 / GLM-5.3), Agent Arena 4.02 at USD 0.12 per task
   (MiMo-V2.6-Pro 3.28 at 0.10), Vals Terminal-Bench 2.1 74.5. Its AA Terminal-Bench 4.0 (27) is
   the one anchor where it lags GLM-5.3 (42) and MiMo (35). It also costs the same as
   MiMo-V2.6-Pro per task on a **USD 60 cap instead of USD 15**, and leads AutomationBench-AA (69).
   **Its flaw is factual:** AA-Omniscience hallucination rate **96.5%**, index −5.3 → gated out
   of `research-synthesis` and of the `D ≤ 1` pair for factual recall.
2. **MiMo-V2.6-Pro is not the coding default.** Independent coding rows: AA TB 4.0 (35) and Agent
   Arena (3.28); nothing else (no DeepSWE or Vals row; its 71.9 DeepSWE is vendor-reported).
   Its strength is reasoning/science (HLE 49.4, CritPt 26.6, SciCode 60.9).
3. **Kimi K3 is a contested coder, not a weak one.** AA TB 4.0 12.6 but Vals TB 2.1 **80.9
   (top)**, Agent Arena **4.18 (top open)**, AA Coding Index 76.2 (top), DeepSWE 66.4 ±8.8. The
   evaluators disagree and the router no longer treats TB 4.0 as the whole story. Kimi also leads
   AA-LCR (88.7), MMMU-Pro (80.5), Harvey LAB (94.6) and AnalystAgent (38.8) — and has the worst
   prompt-injection resistance measured (Gray Swan IPI 52.7% attack success vs Opus 5.5 1.0%,
   Muse 15.9, GLM-5.3 31.5).
4. **GLM-5.3 leads the hardest coding anchors** (TB 4.0 41.9, FrontierSWE v2 30.2) and the
   factual rows (Omniscience index 14.3 with hallucination 29.6%), but is weak in Agent Arena
   (2.36).
5. **Claude's coding lead is now corroborated:** AA TB 4.0 (59.6 / 63.6 vs best open 41.9),
   **FrontierSWE v2 (62.3 / 61.9 vs 30.2)**, **Agent Arena (13.82 / 12.52 vs 4.18)**. DeepSWE is
   a certified tie (not opposition). → BD1 now licenses a Claude direction for `agentic-code` /
   `terminal-tool`; the earlier "OpenCode †" badge there rested on a single AA row.
6. **Rows that went the other way:** `workflow-automation` (ITBench has open models ahead of Opus
   5.5: GLM-5.3-Flash 51.2 vs 38.2; AutomationBench is a tie) and `long-context` (AA-LCR open
   ahead, MLCR-AA Claude 67 / 75 vs best open 51) are *contested* → efficiency, OpenCode †.
7. **Knowledge-work:** Claude's direction stands on GDPval-AA, Briefcase and AnalystAgent;
   Harvey LAB (legal) is a tie (Kimi 94.6 vs Sonnet 93.1 / Opus 91.2).

### 10c. Consensus (output of `derive_opencode_rows.py`, routable models only, best first)
| Capability | Ranking (mean percentile, n anchors) |
|---|---|
| agentic-code / terminal-tool | DeepSeek V4.1 Flash 0.82 (4) · GLM-5.3 0.76 (5) · MiMo-V2.6-Pro 0.73 (2) · Kimi K3 0.63 (5) · Qwen3.8 Max 0.40 · Qwen3.8 Flash 0.30 · GLM-5.3-Flash 0.29 · MiMo-V2.6-Flash 0.21 (NC1: Grok 0.73, Muse 0.70) |
| deep-reasoning | MiMo-V2.6-Pro 1.00 · Kimi K3 0.71 · GLM-5.3 0.64 (NC1: Muse 0.91) |
| knowledge-work | Qwen3.8 Max 0.82 · MiMo-V2.6-Pro 0.77 · Qwen3.8 Flash 0.68 · Kimi K3 0.66 · GLM-5.3 0.59 (NC1: Grok 1.00) |
| workflow-automation | DeepSeek V4.1 Flash 0.80 · GLM-5.3-Flash 0.60 · GLM-5.3 0.59 · Kimi K3 0.56 |
| long-context | Kimi K3 0.81 · GLM-5.3-Flash 0.68 · DeepSeek V4.1 Flash 0.66 · MiMo-V2.6-Pro 0.64 · GLM-5.3 0.57 |
| research-synthesis | GLM-5.3 0.76 · MiMo-V2.6-Pro 0.62 · Kimi K3 0.61 · … · DeepSeek V4.1 Flash 0.09 (NC1: Grok 0.95) |
| science | MiMo-V2.6-Pro 1.00 · Kimi K3 0.86 · GLM-5.3 0.73 |
| doc-data-understanding | Kimi K3 0.88 (2) · Qwen3.8 Flash 0.80 (1) · MiMo-V2.6-Pro 0.50 (1) |

### 10d. Data quirks and gaps (not resolved)
- **Kimi K3: TB 4.0 12.6 (AA) vs TB 2.1 80.9 (Vals)** — different versions/harnesses; both independent.
- **Agent Arena** lists MiniMax M3 at rank 43 with 6.87% — inconsistent with its neighbours, excluded.
  Scores are *relative to the average model*, not absolute pass rates.
- **MiMo-V2.6-Pro OSWorld-Verified 82%, Qwen3.8 Max 86.1%** are vendor-reported; the only independent
  open-model OSWorld 2.0 row is MiniMax M3 at 4.6% — the computer-use gate stays.
- Scale's SWE-bench Pro page (TLS-intercepted), Vals' own site and the Arena per-model pages were not
  fetchable; Vals/Arena values come through benchlm or the leaderboard pages. SWE-bench Pro numbers
  found are vendor-reported and 30% of its public tasks are reportedly broken — unused.
- Gray Swan IPI exists for only four models; prompt-injection resistance is unknown for DeepSeek, MiMo, Qwen.
- Qwen3.8 Flash = AA/Arena "Qwen3.8-Flash-Next" by price and date, not by name — **resolved**
  (iteration-27 Stage 2): different models; the cells are n/p — see §6.

## 11. Claude Haiku 5.5 — the first Claude model on Go (8 October 2026)

Released 7 Oct 2026 (`claude-haiku-5-5`), the same day it appeared on `opencode.ai/docs/go/`
as **`opencode-go/claude-haiku-5-5`**: cap **USD 15** (Go Plus USD 60),
two token-price brackets at 100K. models.dev lists
effort `low · medium · high · xhigh · max` and an adaptive/disabled toggle. Machine-readable
copy: `opencode-evidence.json` → `haiku_5_5`.

**Specs (Anthropic docs, primary).** USD 0.10 / USD 0.50 per MTok up to 100k tokens,
USD 0.50 / USD 2.50 above; cache read USD 0.01; batch −50%. 1M context, 128K output, Jun 2026
cutoff, text+image in. Default effort `medium`. Tokenizer counts ~30% more than Haiku 4.5, so
the headline "−90%" is about −75% in practice (and the 100k step is a 5× jump). Thinking cannot be
disabled in Claude Code. Retirement not sooner than 7 Oct 2027; **Haiku 4.5 not sooner than 15 Oct 2026**.
Claude Code: alias `haiku` → Haiku 5.5 on the Anthropic API from **v2.1.293**; `ultracode` supported.
New safeguard classifiers (`cyber`, `bio`, `frontier_llm`, `general_harms`) can refuse — consistent with
the bio and offensive-security gates, neither of which Haiku carries.

**AA v4.3.2, same-page comparisons.** AA measured two rungs only:

| | Haiku 5.5 High | Haiku 5.5 Max | Sonnet 5.5 High | Sonnet 5.5 Max |
|---|---|---|---|---|
| Intelligence Index | 38 | 43 | 47 | 56 |
| cost / task | USD 0.08 | USD 0.21 | USD 0.88 | USD 5.46 |
| output tokens / task | 55k | 162k | 37k | 197k |
| Terminal-Bench 4.0 | 22 | 33 | 44 | 64 |
| GDPval-AA / Briefcase | 1420 / 1443 | 1620 / 1578 | 1551 / 1639 | 1839 / 1823 |
| AutomationBench | 34 | 35 | 59 | 72 |
| SciCode / HLE / CritPt | 49 / 37 / 19 | 55 / 44 / 19 | 54 / 46 / 25 | 61 / 55 / 31 |
| Omniscience / AA-LCR / GDP.pdf | 6 / 77 / 17 | 11 / 83 / 21 | 21 / 78 / 25 | 32 / 83 / 26 |

Anthropic launch table (vendor, tier A, Terminal-Bench at max): Haiku 5.5 vs Sonnet 5.5 — GDPval-AA 1620 vs 1840,
Briefcase 1578 vs 1824, OSWorld 2.1 72.4 vs 83.9 (partial credit; 37.1 for full tasks), HLE 45.9 vs 56.9,
TB 4.0 39.2 vs 70.6, Chartography 46.4 vs 61.6. Haiku 4.5 was 735 / 614 / 15.7 / 10.2 / 0.0 / 6.4.

**Against the Flash tier (AA Max vs Max).** Haiku 5.5 43 @ USD 0.21 vs GLM-5.3-Flash 42 @ 0.25,
DeepSeek V4.1 Flash 39 @ 0.27, Qwen3.8 Flash 40 @ 0.37, GPT 6 Luna 38 @ 0.07, MiMo-V2.6-Flash 38 @ 0.06. It
leads the tier on HLE (44), CritPt (19), SciCode (55), GDP.pdf (21), Briefcase (1578) and
AA-Omniscience (11), ties TB 4.0 with GLM-5.3-Flash (33) and **is last on AutomationBench (35 vs 53–69)**.
It also streams the fastest (243 tok/s). On output volume it is the heaviest: 162k tokens vs DeepSeek 89k.

**Findings.**
1. **On the Claude line Haiku 5.5 is the light-quota pick.** It gives up 9 index points to Sonnet 5.5 High
   (38 vs 47, AA v4.3.2); the Claude arm is measured by its windows and by capability, never by dollars (iteration-40).
   Reading comprehension is a tie (AA-LCR 77 vs 78 High, 83 = 83 Max). → Rule H1.
2. **Its gaps are exactly the agentic and knowledge-work anchors** (TB −22, AutomationBench −25,
   GDPval −131, Omniscience −15, GDP.pdf −8 at High) → H1's exclusion list. Anthropic itself recommends
   Sonnet 5.5 / Opus 5.5 for "demanding coding assignments".
3. **`xhigh` / `max` do not pay.** Max buys +5 index for 2.6× the cost and 2.9× the tokens, and still sits 4
   points under Sonnet 5.5 High, which uses 37k tokens → E8, Haiku stops at `medium`.
4. **On Go it is dominated** (E9): High 38 @ 0.08 (cap 15) vs MiMo-V2.6-Flash 38 @ 0.06
   (cap 60); Max 43 @ 0.21 vs GLM-5.3-Flash 42 @ 0.25 — cap pressure 0.014 vs 0.0042 of the cap per
   task. `derive_opencode_rows.py` puts it mid-pack (0.53–0.67) on every capability it has ≥ 2 anchors for.
5. **No independent coding evidence beyond AA TB 4.0.** Not on Arena's Agent leaderboard; no DeepSWE,
   Vals, FrontierSWE, MLCR or MMMU-Pro row. benchlm's overall rank (#28 of 887) is a different field size
   from the pool's 784-model ranks and was not mixed in.

**Not resolved.**
- The **`low` and `medium` rungs — the only ones Rule H1 emits — are unmeasured by AA.** The cost claims
  use High (the lowest measured rung) as an upper bound by monotonicity, not as a measurement.
- **First-token time:** AA shows 26 s (High) and 415 s (Max) because hidden thinking counts; DeepSeek V4.1
  Flash streams its reasoning and shows 1.1 s. The two are not comparable, no sub-second Haiku figure exists,
  and Anthropic positions Haiku 5.5 at `low` for chat and voice agents. The `latency-volume` badge row therefore
  stays OpenCode on a measured fact and says so.
- AA's "Non-Hallucination 83%" for Haiku 5.5 (vs 84% for DeepSeek, whose hallucination rate AA elsewhere
  gives as 96.5%) is a different quantity and was not used.
- Cold-agent routing evals for the new rules have not been run (goldens are rule-derived; `--selftest` only
  proves grader ≈ goldens).

**Price drift found on the same pass.** Sonnet 5.5's cache reads were halved on 7 Oct (USD 0.20 → 0.10), so AA's
Sonnet 5.5 Max cost/task fell from USD 7.60–7.67 to **5.46**; Opus 5.5 (USD 5.98 at Max) did not move.
E1 (`Sonnet 5.5 · max` dominated by `Opus 5.5 · xhigh`, 56 @ 3.46) still holds at 1.6× instead of 2.2×.
Agent Arena cost/task refreshed: Opus 5.5 1.67, Sonnet 5.5 3.04, DeepSeek V4.1 Flash 0.13, Luna 0.07.

**Sources (fetched 8 Oct 2026).** `platform.claude.com/docs/en/models/haiku-5-5/overview`, `.../models/overview`,
`.../model-deprecations`, `.../prompting-claude-haiku-5-5`; `code.claude.com/docs/en/model-config`;
`anthropic.com/claude-haiku-5-5`; `artificialanalysis.ai/models/comparisons/claude-haiku-5-5{,-high}-vs-{claude-sonnet-5-5,deepseek-v4-1-flash,gpt-6-luna}`;
`opencode.ai/docs/go/`; models.dev `providers/opencode-go/models/claude-haiku-5-5.toml`; `arena.ai/leaderboard/agent`;
`benchlm.ai/models/claude-haiku-5-5`; kingy.ai, venturebeat.com, datacamp.com (secondary, for the Luna cross-rows).

## 12. Budget-first tiering and the OpenCode-default badge (14 October 2026, iteration-23)

**Why.** The user reported that some Go models burn their quota in a handful of tasks and asked for price-performance pairs
with as much performance as that allows; and that OpenCode should take everything up to where it stops being good enough, with
Claude recommended only where it makes a serious difference.

**Measuring burn.** Go caps were per model on 6 Oct (§1); since 17 Nov they are weights on one shared allowance (§19). Two independent per-task cost figures exist for the pool:

| Model | cap | AA USD/task (Max) | % of cap per AA task | Arena p50 USD/real agent task | agent tasks per month of cap | tier |
|---|---|---|---|---|---|---|
| MiMo-V2.6-Flash | 60 | 0.06 | 0.1% | 0.04 | 1500 | B |
| GLM-5.3-Flash | 60 | 0.25 | 0.4% | 0.10 | 600 | B |
| DeepSeek V4.1 Flash | 60 | 0.27 | 0.5% | 0.13 | 462 | B |
| GPT 6 Luna | 15 | 0.07 | 0.5% | 0.07 | 214 | N |
| Qwen3.8 Flash | 30 | 0.37 | 1.2% | 0.15 | 200 | B |
| MiMo-V2.6-Pro | 15 | 0.13 | 0.9% | 0.10 | 150 | B |
| Muse Spark 1.3 | 60 | ~0.10 | 0.2% | 0.43 | 140 | N |
| DeepSeek V4 Pro | 15 | 0.67 | 4.5% | 0.32 | 47 | D |
| Qwen3.8 Max | 15 | 5.41 | 36% | 0.45 | 33 | **P** |
| GLM-5.3 | 15 | 2.01 (Low 0.85) | 13% (6%) | 0.66 | 23 | **P** |
| Kimi K3 | 15 | 2.00 (Low 1.15) | 13% (8%) | 0.72 | 21 | **P** |
| Grok 4.7 | 15 | 3.74 | 25% | 1.54 | 10 | **P** |

(Historical iteration-23 snapshot — superseded by the single-date Arena 8 Nov 2026 re-derivation and by Rule BUD1's named membership: §14.8.) Both columns split the pool the same way, with a wide gap (35 → 140 tasks per month; 1.2% → 5.7% of the cap per task), so the tier boundary
is not sensitive to which cost figure is used. The 5-hour window is 20% of the cap: one GLM-5.3 AA task at Max uses ~67% of it, one DeepSeek V4.1 Flash
task ~2%. Arena p50 costs are list-price token costs on real agent traces; they are an order of magnitude, not a quote.

**What the tiering changes.** Premium models leave every routed pair (Rule BUD1) and return only as `#2` through A1-OC. Pairs are the
consensus *inside* the budget tier (`scripts/derive_opencode_rows.py`, percentiles taken among budget + NC1 models; the premium consensus is
printed beside it for reference). Where the budget tier is weak, it is weak: the deep-reasoning `#2` is GLM-5.3-Flash (HLE 40, CritPt 15) because the
rest of the tier is lower still (HLE 35–39), and the knowledge-work pair is a three-way tie at 0.83 (MiMo-V2.6-Pro, Qwen3.8 Flash, and Muse Spark under NC1).
Only one budget model (MiMo-V2.6-Pro) has strong reasoning evidence, which is why it leads four rows.

**The badge threshold (Rule SM1).** The earlier badge asked "does Claude lead on independent evidence?" — and for coding and knowledge-work the answer was
yes at every depth. The new question is "is the lead serious *at this depth*?":

- Claude's lead on coding sits on the hardest anchors — AA Terminal-Bench 4.0 (Sonnet 5.5 64, Opus 5.5 60 vs best budget 35), FrontierSWE v2 (62 vs 18),
  Agent Arena (13.8 / 12.5 vs 4.0). On DeepSWE v1.1, which publishes ±6–9 per row, DeepSeek V4.1 Flash 71.7 ties Opus 5.5 72.3 and Sonnet 5.5 70.5.
  Reading DeepSWE as mid-difficulty work and TB 4.0 / FrontierSWE as the hardest work gives the `D = 2` → OpenCode, `D = 3` → Claude split.
  This is an interpretation of which task depth each benchmark represents, not a measured crossover, and it is the single softest step in the rule.
- Deep reasoning (HLE 61 / 55 vs 49, CritPt 32 / 31 vs 27, ARC-AGI-2 92 vs 61) bites at `D = 3`.
- Finished deliverables (GDPval-AA 1866 / 1839 vs 1686, Briefcase 1807 / 1823 vs 1583, AnalystAgent 56 / 58 vs 39) are wide and consistent across
  three AA rows, so `knowledge-work` stays Claude from `D = 2`.
- Every `D ≤ 1` task is OpenCode, including the ones Haiku 5.5 handles (the Claude line still names Haiku). This reverses iteration-22's
  Haiku tie-break on purpose: the user's priority is Claude quota, and DeepSeek V4.1 Flash costs about the same per task as Haiku 5.5 at Max (USD 0.27 vs 0.21 per AA task).
- After a stated OpenCode shortfall at `D ≥ 2` the badge goes to Claude whenever the dominant capability has a BD1 direction (A1-OC).

**Not changed.** Efforts (the `max` that was expensive was GLM-5.3 / Kimi K3; on the Flash tier it is USD 0.25–0.27 per AA task), gates, training rules,
the Claude arm and all Claude-side evidence. `benchmarks.json` / frontiers are untouched.

**Open.** (1) No cold-agent run of the 30 goldens yet. (2) The D=2 / D=3 split above is policy on top of the evidence; if it should move, change one row
of the badge table in `SKILL.md` and its mirror in `evals/policy/routing_policy.json`. (3) MiMo-V2.6-Pro now appears in the `agentic-code` pair on two AA/Arena
anchors only (it has no DeepSWE or Vals row) — the weakest-evidenced pick in the new coding pairs.

## 13. Free models and the Gemini line (20 October 2026, iteration-24)

Trigger: the user wanted (a) the free OpenCode models benchmarked and used where they fit, and (b) the Gemini entitlement from their Google membership
used where Gemini stands out. Everything below was read from the cited page on 2026-10-20; `skill/opencode-evidence.json` → `iteration_24` holds the numbers.

### 13.1 What the Go page looks like now (opencode.ai/docs/go, 29 models)

New against the 8 Oct list: **Gemini 4 Argon Contributor** (USD 60 / 240, *prompts may be used to train Google models*, 2× promo), **MiniMax M3.1 Flash Free**
(Unlimited / Unlimited, no training, limited time), **Beam Free** (Unlimited, limited regions), **LongCat 2.5 Preview Free**, **Step 5 Preview** (USD 60, 4× promo).
**DeepSeek V4.1 Flash's cap rose USD 60 → 80** (tasks/month 462 → 615, still budget). No longer listed: DeepSeek V4 Flash, its Vision Exp, Space Bunny.

### 13.2 The Zen free list, model by model

The page gives no rate limits and no end dates ("limited time"). A third-party probe of the free tier (12 Oct, one run per cell, harness bugs documented by its author — low weight)
saw no 429 at 12 concurrent calls, found `exo-free` returning HTTP 410, and scored `longcat-2.5-preview-free` 3/4 (it mis-summed a structured-output task).

| Free model | What it is | Data | Independent evidence | Verdict |
|---|---|---|---|---|
| **MiniMax M3.1 Flash Free** | `minimax/MiniMax-M3.1-Flash` (models.dev base), Go + Zen | no training | **AA II 43**, AutomationBench-AA 73, TB 4.0 26, HLE 48, CritPt 22, SciCode 53, AA-LCR 80, GDP.pdf 21, MMMU-Pro 79.1, USD 0.22/task, 116 tok/s, TTFT 1.2 s; **hallucination rate 92.8%** (index 15.6) | **Routed (tier F)** — FR1 |
| GLM-5.3-Flash Free | twin of paid `zhipuai/glm-5.3-flash` | no training | = the paid model (II 42) | Twin: named as spill-over, never a pick |
| DeepSeek V4.1 Flash Free | twin of paid `deepseek/deepseek-v4.1-flash`, **200k context / 32k output** | no training | = the paid model (II 39) | Twin (same) |
| MiMo-V2.6-Flash Free | twin of `xiaomi/mimo-v2.6-flash` | **may be used to improve the model** | = the paid model (II 38) | Twin, NC1 only |
| LongCat 2.5 Preview Free | Meituan preview, 1M context | no training | none (AA page 404; vendor figures only) | Unmeasured — never selected |
| Beam Free | unknown | **region-restricted** | none found | Unmeasured |
| Big Pickle / LL Alpha Free / Exo Free | stealth models (identity undisclosed) | **trains** | Big Pickle's SWE Atlas 50.8 is self-reported, single trial | Unmeasured; Exo is HTTP 410 |
| MiMo-V2.5 Free | older MiMo generation | trains | none at v4.3.2 | Never selected |
| Nemotron 3 Ultra Free | NVIDIA 550B-A55B | **logged; "do not submit confidential data"** | **AA II 23 at v4.3.2** (TB 4.0 1, AutomationBench 3) | Dominated by every budget model |
| Nemotron 3.5 Lightning / Super VL Free | NVIDIA | same | Lightning II 24 at *v4.1.1* — not comparable | Never selected |
| Jev 1.13 Free | TypeSafe AI, `/v1/systemone` | — | not a text generator ("structured-decision model") | Not applicable |

**Why only M3.1 Flash joined the pool.** It is the only free model that has both a v4.3.2 row and a data policy compatible with the user's confidential default. On the
Flash tier it leads AutomationBench-AA (73 vs DeepSeek 69), HLE (48 vs 39–40), CritPt (22 vs 14–15) and SciCode (53 vs 51–52) and ties MMMU-Pro, with no cap pressure.
It has **no** DeepSWE / Agent Arena / Vals row, so it cannot lead `agentic-code` (the consensus needs ≥ 2 anchors) — its place is `deep-reasoning` / `science` as `#2` and
`doc-data-understanding` as `#1`. Its hallucination rate (92.8%) is the same failure as DeepSeek V4.1 Flash (96.5%), so the factual-recall gate removes both. It is limited-time:
FR1 records the rows it replaced (GLM-5.3-Flash as `#2`; Qwen3.8 Flash · MiMo-V2.6-Pro for doc-data) so delisting is a one-line revert.

### 13.3 Gemini 4 Argon

Model card 13 Oct 2026 (announced 30 Sep); natively multimodal (text, image, audio, video in; text out); 1,048,576 tokens combined; knowledge cutoff March 2026; **API is paid-tier only
(Tier 1 = billing linked); a free-tier key gets `429 "limit: 0"`**; `thinking_level` `low`/`medium`/`high`, default `medium`, `max` → HTTP 400; USD 2 / 10 per MTok through 30 Nov, **4 / 20 from 1 Dec**.

| Measure (AA v4.3.2 unless noted) | Gemini 4 Argon (High) | MiMo-V2.6-Pro | Sonnet 5.5 | Opus 5.5 |
|---|---|---|---|---|
| Intelligence Index / USD per task | **53** / 1.99 | 46 / 0.13 | 56 (Max) / 5.46 | 58 (Max) / 5.98 |
| Terminal-Bench 4.0 | 57.1 (Vals 57.6) | 35 | 63.6 | 59.6 |
| FrontierSWE v2 (Proximal) | 55.0 | — (GLM-5.3: 30) | 61.9 | 62.3 |
| HLE / CritPt / ARC-AGI-2 | 57.1 / 27.1 / 91.3 | 49 / 27 / — | 55.0 / 31.4 / — | 61.4 / 31.7 / 92.5 (`xhigh`; Max 91.7, High 93.3) |
| **AutomationBench-AA** | **77.5** | 59 | 71.8 | 69.5 |
| **AA-Omniscience index / hallucination rate** | **42.4 / 15.1%** | 8.4 / 40.6% | 32.3 / 47.0% | 46.4 / 58.6% |
| GDPval-AA / Briefcase / AnalystAgent | 1623 / 1486 / 48.8 | 1686 / 1516 / — | 1839 / 1823 / 57.5 | 1866 / 1807 / 56.3 |
| AA-LCR / GDP.pdf / SciCode | 79.7 / 21.8 / 61.8 | 86.3 / 19.2 / 60.9 | 82.7 / 25.8 / 61.0 | 84.7 / 26.2 / 66.9 |
| Speed / TTFT | 84 tok/s / **48.6 s** | 49 / 3.2 s | — | — |

**Where it stands out (and so where GM1 uses it):** factual reliability (the lowest hallucination rate and, bar Opus 5.5, the highest Omniscience index of any model rated here),
AutomationBench-AA (highest of all), deep-reasoning parity with Opus on ARC-AGI-2 (independent), and the far-best non-Claude option on terminal / agentic coding.
**Where it does not:** finished deliverables (GDPval / Briefcase / AnalystAgent are *below* MiMo-V2.6-Pro or Claude), the Claude coding lead (TB 4.0, FrontierSWE v2, and Google's
own table has Opus 5.5 66.4 vs 57.4), long-context reading (AA-LCR 79.7), TTFT (48.6 s at High), and price (USD 1.99 per AA task, 3.98 from 1 Dec).
Vendor-only rows (Google's DeepSWE 77.9, GraphWalks 84.2, OSWorld-2.0 69.2, Gray Swan 0.7) are tier A *vendor_relative* and enter no rule. Independent Kubernetes-manifest
test of one blog (n = 12): none served HTTP 200 (Opus 5.5 3/3) — noted, not weighted.

**Cost reality.** At AA's USD 1.99 per index task, one month of AI Pro's USD 10 credit buys about five such tasks (about half that after 1 Dec); a real agent task is cheaper (Arena p50
runs 0.33–0.77× AA cost for the other models; Argon has no Arena row). That is premium-tier arithmetic, which is why BUD1 keeps Argon out of `D ≤ 2 ∧ R ≤ 2` pairs and GM1 spends it
only on the five rows where it leads, at `D = 3` / `R = 3`.

> **Deprecation caveat (1 & 15 Dec 2026; iteration-65, verified via `ai.google.dev/gemini-api/docs/deprecations` and `changelog`):** Google deprecated `gemini-4-argon` (announced 1 Dec 2026) and removed it from Google AI Studio; effective **15 Dec 2026**, API requests to `gemini-4-argon` from existing projects automatically route to `gemini-4-carbon` at Gemini 4 Carbon rates (`$4 / $20` per 1M tokens) and new projects cannot call it. OpenCode Go (`opencode.ai/console/go` and `/zen/go/v1/models`, 17 Dec 2026) still lists `gemini-4-argon` (USD 15 / 142 req per 5 h), and OpenRouter/Vertex still serve it; whether Go's Argon now routes to Carbon is **UNVERIFIED**. GM1, pairs and rung (`high`) stay unchanged.

### 13.4 The Google membership, and the "server load" error

*Background only since 26 Oct: the user cannot use the membership in OpenCode, so the router relies on Go's Contributor route alone.*

- **The subscription does not include an API key or API quota.** Google AI Pro (USD 19.99) carries Google Developer Program premium benefits: **USD 10/month of Google Cloud credits**
  usable on the Gemini API (AI Ultra: USD 100). They are *not automatic* — activate at developers.google.com/program/my-benefits and choose a billing account; credits expire after
  12 months; one source says a positive prepaid balance may still be required (unverified). Attaching billing moves the key to the **paid tier**.
- **Paid tier:** content is not used to improve Google products; prompts and responses are logged "for a limited period" (unspecified) for misuse detection. **Free tier:** used to improve
  products, human reviewers may read it. The user chose to treat the paid tier like Claude (confidential work allowed) — see the Step 1 confidential row.
- **Third-party login is the risky route.** Google's Antigravity FAQ calls using third-party software with an Antigravity login a Terms-of-Service violation that "can result in suspension or
  termination"; a forum report (19 Feb 2026) has an AI Pro account suspended after one day of OpenCode + Gemini CLI use (no Google reply on the page; outcome unknown). Google recommends an
  AI Studio / Enterprise API key for third-party agents. The router never recommends the OAuth route (Step 7 rule 11).
- **The overload error.** Not reproducible from here (no Gemini key). Two different failures look alike: a **503** is Google-side capacity (retry with exponential backoff, or switch Pro → Flash — Google's own
  advice), and a **429 `limit: 0`** on Argon means the key is free-tier (Argon has none). One independent 9-call test on a paid key saw no 503 and no capacity error; the model card lists
  "hallucinations, occasional slowness, and timeouts" as known limitations and Google suggests 15-minute client timeouts for hard prompts. Rule 11 therefore names both.
- **Gemini 3.8 Flash** (41 @ USD 1.24 per AA task; USD 0.75 / 3.75 through 31 Dec, 1.50 / 7.50 after; has a free tier that trains) is dominated by MiMo-V2.6-Pro on index per dollar (E10); it stays as Argon's fallback.

### 13.5 What changed in the rules

**26 Oct revision — Go's Contributor route is the only Gemini route.** The user cannot use their Google membership inside OpenCode (no OAuth route, no API key in use), so the paid-API assumptions above (confidential work allowed, USD 10/month credits, 503/429 diagnosis, Gemini 3.8 Flash fallback) no longer apply to the router. Argon is `opencode-go/gemini-4-argon-contributor`: Google trains on prompts, so it is **NC1-only**; GM1 is an overlay (right-hand column at `D = 3` / `R = 3` on five rows, `#2` after a shortfall), not a table entry; the confidential default reverts to the pre-GM1 pairs; `research-synthesis` at `R = 3` is Claude † by default and OpenCode † under NC1+Argon. The §13.4 facts stay as background.

**21 Oct follow-up (effort):** the user noticed DeepSeek V4.1 Flash `max` almost never appeared (16 golden DeepSeek picks: 9 `low`, 6 `high`, 1 `max`) — `max` only fired at `D = 3`, and GM1 had moved `D = 3` to Argon. E7 is now `D ≥ 2 → max` on DeepSeek V4.1 Flash, GLM-5.3-Flash and MiniMax M3.1 Flash Free: the only independent measurement of these models is at `max` (DeepSeek non-reasoning 25 → 39 at `max`), `high` had only vendor curves, and `max` costs USD 0.25–0.27 per AA task (about 0.3% of the USD 80 cap). `D ≤ 1` stays `low`.

**6 Nov follow-up (effort):** the opposite complaint — `high` had become unreachable on DeepSeek V4.1 Flash. E7 now gives DeepSeek a three-way rule (`D ≤ 1` `low` · `D = 2` `high` · `D ≥ 3` `max`): the paper's effort-60–80 finding and the API's `high` default place `high` at mid-difficulty, and `max` stays the depth rung where AA's only DeepSeek figure sits. GLM-5.3 and GLM-5.3-Flash keep `low`/`max`; no independent AA `high` row exists for any open model, so the `high` rung carries the vendor caveat in E7.

FR1 (free lane) and GM1 (Gemini slot) are new; BUD1, NC1, CAP1 and A1-OC were reworded; badge row `research-synthesis` at `R = 3` flipped Claude † → OpenCode † (with Argon the OpenCode line beats the
Claude pick on both Omniscience measures); the DeepSeek cap is USD 80; the pool is 19. Mirror: `evals/policy/routing_policy.json` (`gm1_rows`, `free_lane`, `pool.models`). Goldens: 34 evals
(d1/g1/j1/t1/v1/z1/p1/n1/r1 moved; w1–w4 new). `grade_routing.py` rejects a Gemini model on the OpenCode line unless the eval sets `allow_gemini`, and rejects any free model other than M3.1 Flash Free.

**Cold-agent run.** 6 fresh agents read only `SKILL.md`: 33/33 routed evals pass after two corrections (`w2`: NC1 ambiguity → Muse Spark `#2` on `research-synthesis` only; `r1`: prompt sharpened). `i1` was refused by its agent and not re-run; `k1`/`l1` were routed by an agent that had seen other result files (gates are deterministic).

**Open.** (1) `i1` not cold-tested this iteration. (2) Argon's `medium` rung (the default) has no independent figure. (3) M3.1 Flash Free has no
independent coding row and its free status is time-limited. (4) The Antigravity ban report is one forum post. (5) Whether the AI Pro credit needs a prepaid balance is one blog's claim.

**Sources (read 2026-10-20).** opencode.ai/docs/go · opencode.ai/docs/zen · opencode.ai/v2/docs/console/models · opencode.ai/docs/providers · models.dev (`providers/opencode-go/models/gemini-4-argon-contributor.toml`,
`minimax-m3.1-flash-free.toml`; `providers/google/models/gemini-4-argon.toml`; `providers/opencode/models/{glm-5.3,deepseek-v4.1,mimo-v2.6}-flash-free.toml`) · deepmind.google/models/model-cards/gemini-4-argon ·
artificialanalysis.ai (Argon page; comparisons vs MiMo-V2.6-Pro for Argon, Gemini 3.8 Flash, Nemotron 3 Ultra, MiniMax M3.1 Flash) · benchlm.ai/models/{gemini-4-argon,minimax-m3-1-flash} ·
ai.google.dev/gemini-api/{pricing,terms} · blog.google …/gdp-premium-ai-pro-ultra · developersdigest.tech and smartscope.blog (credits) · discuss.ai.google.dev (suspension thread; 429/503 handling) ·
computingforgeeks.com and eesel.ai (Argon API hands-on) · github.com/digithings-ai/digithings PR 5494 (free-tier probe).

> **17 Dec 2026 free-lane refresh (iteration-65):** `flint-v1.1-free` (Recursive, 262k/262k, no paid twin; OpenCode docs: collected data may be used to improve the model, 30-day retention; trains on prompts per Recursive terms, Gemini-only) replaces Flint 40B Free (never selected). `opencode/hy4-flash-free` (0 days, no training per Go docs privacy table) now has a rated Tier B paid twin (`hy4-flash`), so it only gets a Step 7 auto line if Hy4 flash ever enters a pair. `Tidepool Alpha Free` is absent from `/zen/v1/models` on 17 Dec (stays never selected). `MiniMax M3.1 Flash` now has an AA v5 row (index 29.1 @ USD 0.49/task, Omniscience v1.1 acc 45.1% / hall 93.69% [`1 - hall = 6.31%`], no Arena cost → still unrated). `opencode/mimo-v2.6-flash-free`: `docs/console/models/` says *"The team is using this time to collect feedback"* without an explicit no-training clause (unlike DeepSeek, Hy4 flash and SubQ Savant), and `docs/console/go/` is silent on the free twin → **Step 7 Rule 15 withdrawn**.


## 14. Iteration-27 — the 10 November 2026 re-read (Go page, Gemini 4 Argon, MiniMax, Kimi K3.1 Pro, AA Index v5)

Everything below was read from the cited page on 2026-11-10; `skill/opencode-evidence.json` → `iteration_27` holds the numbers. The OpenCode pages carry no date, so
"when" is only given where OpenCode's changelog says it. Arena and Vals block the built-in browser (Cloudflare), so those rows were read by a fetch agent that quoted the table cells.

### 14.1 What changed on Go (against the 20 Oct reading in §13)

| Item | 20 Oct | 10 Nov | Source |
|---|---|---|---|
| Models on the page | 29 | 32 | opencode.ai/docs/go; `/inference/go/v1/models` lists 30 ids |
| Gemini 4 Argon | `gemini-4-argon-contributor`, USD 60 (2× promo), trains on prompts | `gemini-4-argon`, USD 30, "Not used" for training, 50% off through 30 Nov | Go page + catalogue + models.dev |
| MiniMax M3.1 Flash Free | Unlimited, no training | not listed; paid **MiniMax M3.1 Flash**, USD 20, "Not used" for training | Go page; models.dev `minimax-m3.1-flash-free` = deprecated; `minimax-m3.1-flash` comment "Go list price from 2026-10-22" |
| Kimi K3.1 Pro | — | `kimi-k3.1-pro`, USD 15, USD 2 / 10, "Not used" for training, release 2026-10-23 | Go page + catalogue |
| DeepSeek V4.1 Flash cap | USD 80 | USD 100 (changelog v2.2.4, 2026-10-30: "Raised OpenCode Go limits for DeepSeek V4.1 Flash") | Go page; opencode.ai/changelog |
| Plans | Go USD 10, Go Plus USD 40 | + **Go Teams** USD 20 per member, USD 5/month above Go on every model, Extra Usage on by default (changelog 2026-10-28) | Go page; opencode.ai/console/changelog/go-teams |
| New listings | — | Hy4 ("New", USD 60, released 2026-11-04), Iceman Contributor Free (trains, limited time), LongCat 2.5 Free (hosted in China) | Go page + catalogue |

Unchanged and re-read: every Go cap in the pool table, Muse Spark 1.3 and 1.2 Contributor (trains on prompts),
the DeepSeek peak window (01:00–04:00 and 06:00–10:00 UTC, Monday–Friday, 2× price), and the effort variants of every pool model (catalogue). Not stated anywhere: when the Argon, MiniMax and Kimi
changes happened, the Argon cap after 30 Nov, and whether a Contributor route returns.

### 14.2 Gemini 4 Argon — the evidence for lifting the confidential gate

Three first-party sources agree, so Argon leaves the NC1-only overlay (Rule GM1 rewritten; the slot itself — `D = 3` or `R = 3`, right-hand column, five rows — is unchanged):

- Go privacy table, training column: `Gemini 4 Argon — Not used`.
- Go pricing table, verbatim row: `Gemini 4 Argon (50% off)	$4.00 $2.00	$20.00 $10.00	$0.20 $0.10	-	$30`, note "Gemini 4 Argon: The 50% discount applies through November 30, 2026."
- Go's own catalogue (`/inference/go/v1/models`) has `gemini-4-argon` (price 2 / 10 / 0.1, `multipliers: [{when: date >= 2026-12-01, factor: 2}]`, efforts low / medium / high, context 1,048,576) and has **no** `gemini-4-argon-contributor`;
  models.dev marks `gemini-4-argon-contributor` `status = "deprecated"` and its `gemini-4-argon` comment reads "the multiplier restores list prices from 2026-12-01".

Not established: the cap after 30 Nov (the page prints the cap next to the discounted price) and whether the Contributor route comes back. The 20 Oct "USD 60 promo" was a doubled cap; the page now shows USD 30.

**tasks/month.** Arena Agent, 8 Nov 2026: Gemini 4 Argon (High) cost per task P50 USD 0.78, with the page's price column reading "USD 2 / USD 10" (the half-price Go price) → 30 ÷ 0.78 = **38** now. At list prices the cost per task roughly doubles, so ≈ **19** from 1 Dec
(derived; the cap after 30 Nov is not stated). BUD1's premium threshold is 35: Argon is just above it today and below it after the promo, which is why the slot stays restricted to `D = 3` / `R = 3` and the Evidence line names the price.

Independent rows read today: Vals Terminal-Bench 4.0 57.58 (rank 9; Fable 5.2 and Opus 5.5 65.15, Kimi K3.1 Pro 63.64), Vals Vibe Code Bench v1.1 91.91 (rank 3), Arena Agent net improvement 10.83% ±0.87 (rank 8), AA v5 Index 50 at USD 9.95 per task,
AutomationBench-AA 78% (the AA announcement's leader). The Omniscience / hallucination comparison with Sonnet 5.5 (42 vs 32; 15% vs 47%) is **AA-Omniscience v1** on both sides — same version.

### 14.3 MiniMax M3.1 Flash Free leaves, the paid listing stays unrated

models.dev gives both listings the same `base_model = "minimax/MiniMax-M3.1-Flash"`, and AA's entity "MiniMax-M3.1-Flash" (v5: 29 at USD 0.49 per task) is that model. The skill still does not copy the Free listing's
frozen v4.3.2 anchors (HLE 48, CritPt 22, SciCode 53, AutomationBench 73, GDP.pdf 21, MMMU-Pro 79) onto the paid USD 20 listing: Go's paid endpoint has no independent coding, Arena or DeepSWE row, no tasks/month figure, and its
identity with the endpoint AA tested is not stated. It is "never selected". The three rows that used the free model revert exactly as FR1's own fallback text said:
`deep-reasoning` MiMo-V2.6-Pro · GLM-5.3-Flash, `science` MiMo-V2.6-Pro · GLM-5.3-Flash, `doc-data-understanding` Qwen3.8 Flash · MiMo-V2.6-Pro — each confirmed by `scripts/derive_opencode_rows.py`
(deep-reasoning: MiMo-V2.6-Pro 1.00, GLM-5.3-Flash 0.58; science: MiMo-V2.6-Pro 1.00, GLM-5.3-Flash 0.42 tied with DeepSeek 0.42; doc-data: Qwen3.8 Flash 1.00 and MiMo-V2.6-Pro 0.50, one anchor each).
The free lane is now Zen only (`glm-5.3-flash-free`, `deepseek-v4.1-flash-free`, `minimax-m3.1-flash-free`: "free on OpenCode for a limited time ... does not use your data for model training").

### 14.4 Kimi K3.1 Pro

Go: USD 15 cap (Plus 60, Teams 20), USD 2 / 10 per MTok, 0 days, not trained on, context 1,048,576, image and video input, efforts `low` / `high` / `max` with `max` as default, open weights per the catalogue
(AA's announcement says the weights are "not yet released"; models.dev says they were announced for release by 4 Nov — not checked). AA v5 Index 46 at USD 3.68 per task, the top open-weights model; per-evaluation: Terminal-Bench 4.0 67.2
(the highest AA lists), FrontierCode 2.0 25.5, HLE-Diamond 37.3, Terminal-Bench-Science 34.3. Same-version rows added to `opencode-evidence.json` (non-Elo anchors only): TB 4.0 67.2, HLE 52.5, CritPt 24.6, AA-LCR 86.3, SciCode 60.8,
AutomationBench 73.3, GDP.pdf 31.4, Omniscience v1 29.5 / hallucination 43.9%. Vals TB 4.0 63.64 (rank 4), Vibe Code 84.89 (rank 19), Arena Agent 5.24% ±1.12 (rank 13) at USD 1.25 P50 → 15 ÷ 1.25 = **12 tasks/month**: tier P.
Premium consensus (`derive_opencode_rows.py`, percentiles over the full pool): deep-reasoning 0.92 (Kimi K3 0.68), science 0.88 (0.81), long-context 0.85 (0.81), doc-data 1.00 (0.85) — hence "Kimi K3.1 Pro in place of Kimi K3" in A1-OC, with `low-confidence`
because Kimi K3 has no AA v5 row. On `agentic-code` and `workflow-automation` it also tops the premium reference (0.74 / 0.59 for GLM-5.3), on one anchor each (TB 4.0, AutomationBench) — **not applied**: A1-OC keeps GLM-5.3 there (open decision).

### 14.5 AA Intelligence Index v5 — what happened to each anchor the skill uses

Announcement 2026-10-27; pages label the Index "v5.0.1". Weights: Knowledge Work 25 (AA-Briefcase 15, AutomationBench-AA 5, GDP.pdf 5), Coding 25 (FrontierCode 2.0 15, Terminal-Bench 4.0 10), Science 25 (Terminal-Bench-Science 15, CritPt v2 hard 10),
General 25 (AA-Omniscience v1.1 15, HLE-Diamond 10). AA gives no v4.3.2 → v5 conversion and no statement about whether v4.3.2 scores stay available (the announcement says "v4.3"). Median output tokens per task rose from 35k to 59k.

| Anchor in the skill | Status after v5 | Evidence read 10 Nov | Use |
|---|---|---|---|
| Terminal-Bench 4.0 | kept in the Index, same benchmark | Opus 5.5 59.6, Sonnet 5.5 63.6, GLM-5.3 41.9, MiMo-V2.6-Pro 34.8, Grok 4.7 25.8, Qwen3.8 Max 38.9, GPT-6 Luna 12.6, Haiku 5.5 32.8 = the frozen values | old and new rows comparable; DeepSeek V4.1 Flash "1017" reads 33.8 vs the frozen 26.8 of the earlier revision → not comparable |
| AA-Briefcase v1.1 | kept | Elo drifts a few points as models are added (Opus 1800.6 vs frozen 1807; MiMo-V2.6-Pro 1511.7 vs 1516) | comparable within CI-sized noise; not mixed across dates |
| AutomationBench-AA | kept | Opus 69.5, Sonnet 71.8 reproduce | comparable |
| GDP.pdf | kept | Opus 26.2, MiMo-V2.6-Pro 19.2 reproduce | comparable |
| GDPval-AA v2.1 | removed from the Index; page tagged **Legacy**, still measures new models | Opus 1866.3 reproduces; MiMo-V2.6-Pro 1692 vs frozen 1686 | old rows comparable with each other |
| AA-LCR v1.1 | removed; **Legacy** | Opus 84.7, Sonnet 82.7 reproduce | old rows comparable with each other |
| SciCode | removed; "**Under review** following an independent audit of the dataset" | Opus 66.9 reproduces | only behind a † cell |
| HLE | replaced by **HLE-Diamond** (different 1,000-question set); HLE page **Legacy**, still measured | Opus 61.4, Sonnet 55.0, MiMo-V2.6-Pro 49.4 reproduce | HLE rows never meet HLE-Diamond rows |
| CritPt | replaced by **CritPt v2 hard subset**; original-dataset page kept | Opus 31.7, Sonnet 31.4 reproduce | CritPt rows never meet v2 rows |
| AA-Omniscience | **v1.1** (3,000 questions, down from 6,000; scores on average 2 points lower) | the data's `omniscienceV1` field reproduces v1 (Opus 46.4 / 58.6%, Sonnet 32.3 / 47.0%, MiMo-V2.6-Pro 8.4 / 40.6%) | the Argon-vs-Sonnet comparison stays inside v1 |
| MLCR-AA | hub tag "**Updated**" | Opus 27.8, Sonnet 41.7, MiMo-V2.6-Pro 12.8 vs frozen Claude 67 / 75, best budget 51 | frozen rows labelled "previous version"; no cross-version comparison |
| Arena Agent Arena | relative to the day's average model | DeepSeek 2.07 (20261017 revision) vs frozen 4.02; Opus 19.96 vs 13.82 | 8 Nov rows never meet 6 Oct rows |
| AA-AnalystAgent, Harvey LAB, EnterpriseOps-Gym, ITBench, 𝜏³-Banking, MMMU-Pro | not in the Index; Harvey LAB-AA is now "v1.1" ("Updated"), 𝜏³-Banking "Legacy"; the others carry no change tag | not re-read value by value | frozen; Harvey LAB only ever backed a tie |
| DeepSWE v1.1, FrontierSWE v2, ARC-AGI-2, Vals TB 2.1 | not AA | not re-read this iteration | frozen |

New v5 anchors usable for the pool but not wired in: FrontierCode 2.0 and Terminal-Bench-Science exist only for the models in the page data (budget Flash models other than DeepSeek are absent), so no budget-tier consensus can be derived.

### 14.6 AA v5 rows for the pool (live leaderboard 2026-11-10, `index (USD per task)`)

Fable 5.2 max 65 (26.54) · xhigh 62 (14.83) · high 62 (9.08) · medium 56 (3.80) · low 54 (3.10) — Opus 5.5 max 59 (10.04; the 27 Oct text says 58, the live data 59.1) · xhigh 57 (6.05) · high 52 (3.46) · medium 48 (2.45) · low 35 (0.98) —
Sonnet 5.5 max 55 (10.02) · xhigh 50 (4.09) · high 42 (1.64) · medium 31 (0.78) · low 26 (0.51) — Haiku 5.5 max 36 (0.41) · xhigh 35 (0.25) · high 30 (0.16) · medium 25 (0.09) · low 19 (0.04) — Gemini 4 Argon high 50 (9.95) — Kimi K3.1 Pro 46 (3.68) —
Grok 4.7 xhigh 35 (7.77) / high 35 (6.18) / low 31 (2.92) — Tencent Hy4 35 (1.03) — Qwen3.8 Max "0902" 34 (10.02) — DeepSeek V4.1 Flash "1017" max 33 (0.60) / high 29 (0.46) / non-reasoning 19 (0.43) — GLM-5.3 max 32 (5.01) / low 23 (1.57) —
MiMo-V2.6-Pro 30 (0.26) — MiniMax-M3.1-Flash 29 (0.49) — GPT-6 Luna max 28 (0.15) / xhigh 23 / high 21 / medium 18 / low 10 — GLM-5.3-Flash 28 (0.58) — MiMo-V2.6-Flash 27 (0.13) — MiniMax-M3 19 (1.29) — Gemini 3.8 Flash high 31 (cost not read).
Not on the page: Kimi K3, Muse Spark 1.3, DeepSeek V4 Pro, Kimi K2.7 Code, Qwen3.7 Plus; "Qwen3.8-Flash-Next" has no index. Open models lost 12–16 points against v4.3.2 (MiMo-V2.6-Pro 46 → 30, GLM-5.3 45 → 32), Claude at most 7 (Haiku 5.5 43 → 36).
The router's badge uses per-capability anchors, not the Index, so the gap changes no rule; it does make the budget tier's lag behind Claude on this aggregate larger than the frozen table shows.

### 14.7 Open items

(1) Whether Go serves DeepSeek V4.1 Flash "1017" and Qwen3.8 Max "0902". (2) The Argon cap after 30 Nov and a possible Contributor return. (3) Hy4 (AA v5 35 at USD 1.03, USD 60 cap on Go, Arena Agent 4.66% at USD 0.60, Vals TB 4.0 39.39) has no coding row that is comparable with the budget tier in one version: never selected, candidate for the next pass.

### 14.8 Stage 2 resolutions (10 Nov 2026)

**Qwen3.8 Flash identity (D2 + D5).** Bounded check: AA (leaderboards/models, AA-Briefcase v1.1, GDPval-AA v2.1, model pages) and Arena (Agent, Code/WebDev) have no row for a plain "Qwen3.8 Flash" - only "Qwen3.8-Flash-Next" (open-weights, 256k per AA's model page and every models.dev `alibaba/qwen3.8-flash-next` entry). Go's served `qwen3.8-flash` is a different model (closed weights, `limit.context` 1,000,000 in Go's own catalogue and models.dev's `opencode-go` entry). Repo rule applied: every Qwen3.8 Flash benchmark-derived cell is `n/p`, its tasks/month is `n/p`, and it is never selected (unrated) - the same treatment as the paid MiniMax M3.1 Flash listing. Go-derived facts stay (cap USD 30, 1M context, image input, effort list).

**Context gate (D2).** The Step 1 gate "Context > 256k tokens — Qwen3.8 Flash removed" is deleted: 256k is the Flash-Next window; Go's catalogue says 1M. The Grok 4.7 500k gate stays.

**tasks/mo (D1).** One single-date snapshot: Agent Arena page of 8 Nov 2026 ("Nov 8, 2026 — 2,750,973 sessions — 57 models", read 2026-11-10), Cost/Task (P50), `round(cap / p50)`: MiMo-V2.6-Pro 88 (0.17), GLM-5.3 14 (1.08), Kimi K3 18 (0.84), Grok 4.7 5 (2.84), Muse Spark 1.3 128 (0.47), GLM-5.3-Flash 375 (0.16), MiMo-V2.6-Flash 857 (0.07), DeepSeek V4.1 Flash 714 (0.14), GPT 6 Luna 188 (0.08), Qwen3.8 Flash n/p, Qwen3.8 Max 12 (1.20), DeepSeek V4 Pro n/p (no row), MiniMax M3 171 (0.35), Kimi K2.7 Code n/p (no row), Qwen3.7 Plus 400 (0.15), Claude Haiku 5.5 188 (0.08), Gemini 4 Argon 38 (0.78), Gemini 3.8 Flash — (no Go cap), Kimi K3.1 Pro 12 (1.25). Rule BUD1 now states tier membership **by name** (premium five never in a pair; budget tier = MiMo-V2.6-Pro, GLM-5.3-Flash, MiMo-V2.6-Flash, DeepSeek V4.1 Flash), and `scripts/check_opencode_pool.py` checks membership plus the sanity bound that the premium five stay at or below 35 tasks/month (they are at 5-18).

**Pairs after the re-derive.** `knowledge-work` MiMo-V2.6-Pro · GLM-5.3-Flash (MiMo leads both GDPval 1686 and Briefcase 1516 in the budget tier; GLM-5.3-Flash 1647 / 1454 is the next budget model); `doc-data-understanding` MiMo-V2.6-Pro · DeepSeek V4.1 Flash (the two anchor leaders that take image input: GDP.pdf 19 and MMMU-Pro 77). All other rows unchanged.

**AA intervals (D3).** Verified per benchmark on the pages read 2026-11-10: AA-Briefcase v1.1 and GDPval-AA v2.1 publish 95% intervals (Briefcase Sonnet 5.5 (Max) 1816 -10/+12, Opus 5.5 (Max) 1801 -10/+10, MiMo-V2.6-Pro 1512 -9/+9; GDPval Opus 1866 ±26, Sonnet 1838 ±23, MiMo-V2.6-Pro 1692 ±20 - the gaps clear the intervals); the Intelligence Index, Terminal-Bench 4.0 and the score-based rows (HLE, CritPt, Omniscience, AutomationBench-AA, GDP.pdf, AnalystAgent, LCR, SciCode) publish none. Step 5's "AA publishes none" sentence is narrowed accordingly and the knowledge-work badge cell carries the +/- values. No badge cell changes side.

**Sources (read 2026-11-10).** opencode.ai/docs/go · opencode.ai/inference/go/v1/models · opencode.ai/docs/zen · opencode.ai/changelog · opencode.ai/console/changelog/go-teams · raw.githubusercontent.com/anomalyco/models.dev/dev/providers/opencode-go/models/{gemini-4-argon,
gemini-4-argon-contributor,minimax-m3.1-flash,minimax-m3.1-flash-free,kimi-k3.1-pro}.toml · artificialanalysis.ai (articles/artificial-analysis-intelligence-index-v5, leaderboards/models, evaluations and the data embedded in /evaluations/terminalbench-4-0) ·
arena.ai/leaderboard/agent (8 Nov) · vals.ai/benchmarks/{terminal-bench-4,vibe-code} (9 Nov).


## 15. Iteration-28 — the 11 November 2026 update (Go serves DeepSeek V4.1 Flash 1017)

All figures below were read on 2026-11-11 from the cited page; `skill/opencode-evidence.json` → `iteration_28` holds them. Vendor figures and independent figures are labelled. Nothing was copied from memory.

### 15.1 Identity — which DeepSeek build Go serves (vendor, first-party)

- Go catalogue (`opencode.ai/inference/go/v1/models`): id `deepseek-v4.1-flash`, name **"DeepSeek V4.1 Flash 1017"**, `canonical_id` `deepseek/deepseek-v4.1-flash-1017`, release 2026-10-17, efforts `low` / `high` / `max`, text + image, 1,000,000 context.
- models.dev commit `975b6bb` (anomalyco/models.dev, 2026-11-10T19:34Z, after the iteration-27 merge): *"Serves DeepSeek-V4.1-Flash-1017 (Go and Free were updated to the October 17 build on 2026-10-20)"*; `base_model` moved to `deepseek/deepseek-v4.1-flash-1017`. When the catalogue *name* changed is not stated.
- Independent corroboration: AA marks its earlier "DeepSeek V4.1 Flash" page deprecated ("DeepSeek has launched a newer release, DeepSeek V4.1 Flash 1017. We suggest considering it instead").
- The Zen free twin `deepseek-v4.1-flash-free` points at the same 1017 build.

### 15.2 Same-revision rows (independent; AA, Vals, Arena) and the previous revision

| Measure | 1017 (served) | Previous revision (kept in the evidence file only) | MiMo-V2.6-Pro (same page, same day) | Source |
|---|---|---|---|---|
| AA Index v5 (USD/task) | `max` 32.6 (0.60) · `high` 28.6 (0.46) · non-reasoning 18.5 | v4.3.2 39 (0.27) — a different index version | 29.9 (0.26) | AA model pages |
| AA Terminal-Bench 4.0 | `max` 33.8 · `high` 28.8 | 26.8 | 34.8 | AA |
| Vals Terminal-Bench 4.0 (updated 9 Nov) | 31.82 | 19.70 ("DeepSeek V4.1 Flash") | 31.31 | vals.ai |
| Arena Agent, net improvement (10 Nov) | 2.07 ±0.52, USD 0.14 p50, 84,249 sessions | 4.02 (Oct snapshot) — not comparable | 2.30 ±0.91, USD 0.17 | arena.ai |
| GDPval-AA v2.1 (95% interval) | `max` 1745.77 (1724.98–1766.56); `high` **no value** | 1600 | 1692.05 (1672.07–1712.03) | AA |
| AA-Briefcase v1.1 (95% interval) | `max` 1570.42 (1560.41–1580.42); `high` 1415.70 (1405.12–1425.98) | 1417.22 | 1511.68 (1503.15–1521.02) | AA |
| HLE / CritPt / SciCode / AA-LCR / GDP.pdf / MMMU-Pro / AutomationBench-AA (`max`) | 43.3 / 24.0 / 55.9 / 82.7 / 17.2 / 80.6 / 66.6 | 39.2 / 14.3 / 51.9 / 84.0 / 12.8 / 77.0 / 68.9 | 49.4 / 26.6 / 60.9 / 86.3 / 19.2 / n/p / 58.6 | AA (the legacy pages still measure these) |
| Speed | 142 tok/s, 49.4 s to the first answer token | 222 tok/s, TTFT 1.1 s (different measure — reasoning counted) | n/p | AA |

Not mixed in: the 1017 MLCR-AA value (26.7) belongs to the *updated* MLCR-AA, while the anchor's other rows are the previous version. DeepSWE has **no 1017 row**; the benchlm row "DeepSeek-V4.1-Flash" 71.7 ±6.3 does not state its revision → note only. ITBench and AnalystAgent have no 1017 row.

### 15.3 E7 — the D=2 `high` rung (rule unchanged)

AA publishes `high` and `max` for 1017, but the Index (28.6 vs 32.6) and Terminal-Bench (28.8 vs 33.8) rows carry no interval, so the rung choice is **UNRESOLVED** on AA's score rows and stays on the vendor curve (§4c). **GDPval-AA publishes the `max` rung only**, so it cannot separate the rungs. The one interval-bearing row that has both rungs, **AA-Briefcase v1.1, separates them** (`max` 1570 (1560–1580) vs `high` 1416 (1405–1426), a 155-Elo gap with disjoint intervals; `high` also sits below MiMo-V2.6-Pro's 1512 (1503–1521)). The instruction was to leave the `high` rule unchanged unless GDPval-AA separated the rungs; it did not, so the rule is unchanged and the Briefcase gap is reported for a decision. Consequence recorded in SKILL.md: the Step 4-OC evidence for DeepSeek is `max`-rung, and the `knowledge-work` cell says so (the badge there is Claude from `D = 2` regardless).

### 15.4 Factual-recall gate (kept; rationale rewritten)

AA-Omniscience **v1.1** (the only version with a 1017 row), same page, no interval published:

| Model | Index | Accuracy | Hallucination |
|---|---|---|---|
| DeepSeek V4.1 Flash 1017 `max` / `high` | 0.9 / 1.5 | 39.6% / 38.9% | **64.1% / 61.2%** |
| MiMo-V2.6-Pro | −4.5 | 34.8% | 60.2% |
| MiMo-V2.6-Flash | −10.8 | 27.2% | 52.2% |
| GLM-5.3-Flash | 0.7 | 28.2% | 38.3% |

The 96.5% figure (v1) belonged to the previous revision. Same-version, the served model is a few points above MiMo-V2.6-Pro (the factual-recall `#1`) and far above GLM-5.3-Flash on hallucination, with a higher index than either; nothing singles it out as the worst. The gate stays as a conservative rule (a 64% hallucination rate is high in absolute terms) and its text now says exactly that. The anchors in the evidence file still hold the v1 values (MiMo-V2.6-Pro 8.4 / 40.6%); on v1.1 MiMo-V2.6-Pro reads −4.5 / 60.2%, a larger v1 → v1.1 drop than AA's "about 2 points" statement for the Index.

### 15.5 What moved (output of `scripts/derive_opencode_rows.py`, run before and after the re-base)

Consensus after the re-base (budget tier, at least 2 anchors to lead): `agentic-code` MiMo-V2.6-Pro 0.90 · DeepSeek 0.60 · GLM-5.3-Flash 0.48; `deep-reasoning` MiMo 1.00 · DeepSeek 0.60 · GLM-Flash 0.30; `knowledge-work` DeepSeek 0.90 · MiMo 0.70 · GLM-Flash 0.30; `workflow-automation` GLM-Flash 0.65 (DeepSeek has one anchor, AutomationBench-AA, and cannot lead); `long-context` MiMo 0.67 · GLM-Flash 0.60 · DeepSeek 0.40 (n=1); `science` MiMo 1.00 · DeepSeek 0.60 · GLM-Flash 0.20; `research-synthesis`, `doc-data-understanding` unchanged.

| Row | Before | After | Reason |
|---|---|---|---|
| `agentic-code`, `terminal-tool` | `R ≤ 2` DeepSeek · MiMo; `R = 3` MiMo · DeepSeek | MiMo · DeepSeek in both | the old DeepSeek lead rested on DeepSWE, Agent Arena (Oct) and Vals TB 2.1, all previous revision / unspecified; on 1017 rows MiMo-V2.6-Pro leads or ties (AA TB 4.0, Vals TB 4.0, Arena Agent) |
| `deep-reasoning` | MiMo · GLM-5.3-Flash | MiMo · DeepSeek | 1017's HLE 43.3 / CritPt 24.0 beat GLM-5.3-Flash 39.9 / 15.4 (the previous revision's 39.2 / 14.3 did not) |
| `knowledge-work` | MiMo · GLM-5.3-Flash | DeepSeek · MiMo | 1017 leads both Elo rows with disjoint 95% intervals (GDPval-AA +54, Briefcase +59) |
| `workflow-automation` | DeepSeek · GLM-Flash | GLM-Flash · DeepSeek | DeepSeek's ITBench (46.9) is the previous revision; with one 1017 anchor it cannot lead |
| `long-context` | `R ≤ 2` and `R = 3` DeepSeek · GLM-Flash | `R ≤ 2` GLM-Flash · MiMo; `R = 3` MiMo · GLM-Flash | DeepSeek has one same-version anchor (AA-LCR); the band is MiMo / GLM-Flash and PO1 orders it by cap efficiency, then by the AA-LCR leader |
| `science` | MiMo · GLM-Flash | MiMo · DeepSeek | 1017's SciCode 55.9 / CritPt 24.0 beat GLM-5.3-Flash 51.6 / 15.4 |
| unchanged | `D ≤ 1`, `research-synthesis`, `doc-data-understanding`, `latency-volume`, anything else | | |

No badge cell changed side. Goldens that moved (10): `b1`, `b2`, `c1` (agentic-code order), `e1` (two-tag pick), `f1`, `u1` (knowledge-work), `m1` (workflow order), `n1` (science `#2`), `p1` (A1-OC: `#1` is now MiMo-V2.6-Pro, no DeepSeek line), `w1` (GM1: Argon `#1`, the row's `#1` GLM-5.3-Flash `#2` at `max`, no DeepSeek line). The rest only had figure wording re-labelled.

### 15.6 DeepSWE v1.1 refresh (benchlm mirror, low confidence)

Source: `benchlm.ai/benchmarks/mercordeepswe11`, "Updated November 10, 2026 capture", 57 configurations (Mercor's own page was not read; the repo already used this mirror). Changed: Kimi K3 66.4 ±8.8 → 72.9 ±6.6; GLM-5.3 70.5 → 72.0 ±6.3. New rows: GLM-5.3-Flash 64.3 ±6.5, Muse Spark 1.3 (xhigh) 67.8 ±6.9, Claude Haiku 5.5 59.9 ±7.7, Grok 4.7 (xhigh) 33.3 ±6.0. Unchanged: Opus 5.5 72.3 ±7.3, Sonnet 5.5 70.5 ±7.7, GPT 6 Luna 67.0 ±6.8, DeepSeek V4 Pro 0813 56.3, Qwen3.8 Max 53.1, Kimi K2.7 Code 30.1, MiniMax M3 9.1. MiMo-V2.6-Pro still has no row; DeepSeek-V4.1-Flash 71.7 ±6.3 is a row of unstated revision (note only).

### 15.7 Arena refresh — one snapshot, 10 Nov 2026

Agent Arena page headed "Nov 10, 2026" (read 11 Nov; the page updates live — costs moved by a cent between two reads that day; the second read is used). Cost/task P50 → tasks/month = round(cap ÷ cost): MiMo-V2.6-Pro 0.17 → 88 · GLM-5.3 1.12 → 13 · Kimi K3 0.82 → 18 · Grok 4.7 2.79 → 5 · Muse Spark 1.3 0.46 → 130 · GLM-5.3-Flash 0.16 → 375 · MiMo-V2.6-Flash 0.07 → 857 · DeepSeek 1017 0.14 → 714 · GPT 6 Luna (Max) 0.08 → 188 · Qwen3.8 Max 1.22 → 12 · MiniMax M3 0.37 → 162 · Qwen3.7 Plus 0.16 → 375 · Claude Haiku 5.5 (High) 0.08 → 188 · Gemini 4 Argon 0.73 → 41 (≈ 20 at list prices) · Kimi K3.1 Pro 1.24 → 12. Changed against 8 Nov: GLM-5.3 14 → 13, Muse Spark 128 → 130, MiniMax M3 171 → 162, Qwen3.7 Plus 400 → 375, Argon 38 → 41. Tier membership is by name (BUD1); the premium five stay at 5–18. The net-improvement column of the Arena anchor was refreshed to the same page (Opus 5.5 19.53, Sonnet 5.5 16.10, Argon 10.70, Kimi K3.1 Pro 4.99, MiMo-V2.6-Pro 2.30, DeepSeek-20261017 2.07, GLM-5.3-Flash 2.98, …); the 6 Oct values are gone from the anchor and are never compared with these.

### 15.8 Time-boxed items due 30 Nov 2026 — status only (no post-30-Nov values)

- Gemini 4 Argon half price: Go and Zen pages — "The 50% discount applies through November 30, 2026"; the catalogue carries a ×2 multiplier from 2026-12-01; cap USD 30; the cap after 30 Nov is not stated.
- Opus 4.8 `/fast`: Claude Code docs — deprecated 2026-10-30, removed 2026-11-30, the API rejects requests after that date.

### 15.9 Notes only (no routing rule touched)

- Go page: 32 models listed, 30 ids in the catalogue; caps, prices, training flags, effort variants and contexts of the 19 pool models are identical to the 10 Nov reading. New page sections (pay with credit, validated clients, restricted-model privacy switches) do not concern the router. Console changelog 9–10 Nov: "Connect other coding agents", Claude/ChatGPT subscription usage counted at USD 0.
- Step 5 Preview (Go cap USD 15): AA v5 28.5, Vals TB 4.0 31.82, Arena Agent 3.71 ±1.39 at USD 0.63 — never selected; Hy4: AA v5 34.6, Vals 39.39, Arena 5.08 ±1.31 (Preliminary); Gemini 4 Carbon (AA v5 60) is Zen-only.
- Qwen3.8 Max: Go catalogue context 1,000,000 (the table's 984k is AA's); whether Go serves the "0902" revision is still not stated.
- Free lane: LongCat 2.5 Free has a 100 requests/day limit on Zen (the Go page says Unlimited); Zen also lists Flint 40B Free and Inkling 2 Small Free (may train); Crouton Alpha Free was added 2026-11-06 and deprecated 2026-11-09. FR1 is unaffected.
- OpenCode tool: v2.2.5 (30 Oct), v2.2.6 (6 Nov), v2.2.7 (10 Nov) change nothing about variants, model ids or `variant_cycle` (`ctrl+t`, still in the keybinds page). The docs now describe `provider/model#variant` for `--model`, agents and commands; the root `model` setting keeps no variant. The README's step ④ gained that line.

### 15.10 Open items

(1) Whether DeepSeek's DeepSWE row (revision unstated) is the 1017 build. (2) The D=2 `high` rung for knowledge-work-like rows: Briefcase `high` 1416 is below MiMo-V2.6-Pro 1512 — decision for the owner. (3) The Argon cap after 30 Nov. (4) Whether Go serves Qwen3.8 Max "0902". (5) AA's first-answer-token time for 1017 (49.4 s) counts hidden reasoning and is not the 1.1 s streamed time the latency row used; the `latency-volume` row stays on speed (142 tok/s) and says so.

**Sources (read 2026-11-11).** opencode.ai/docs/go · opencode.ai/docs/zen · opencode.ai/inference/go/v1/models · opencode.ai/changelog · opencode.ai/console/changelog · opencode.ai/docs/{models,keybinds,config,agents,commands} · github.com/anomalyco/models.dev commit 975b6bb and the commit list for `providers/opencode-go` · artificialanalysis.ai/models/{deepseek-v4-1-flash, deepseek-v4-1-flash-1017, deepseek-v4-1-flash-1017-high, glm-5-3-flash} (embedded model data) · arena.ai/leaderboard/agent (header "Nov 10, 2026") · vals.ai/benchmarks/terminal-bench-4 (updated 11/9/2026) · benchlm.ai/benchmarks/mercordeepswe11 (mirror) · code.claude.com/docs/en/fast-mode.


## 16. Iteration-29 — per-rung evidence and the two-rung DeepSeek rule (12 November 2026)

All figures read on 2026-11-11/12 from the cited page; `skill/opencode-evidence.json` → `iteration_29` holds them. Question: DeepSeek V4.1 Flash 1017 sits on Step 4-OC rows whose evidence was measured at the `max` rung, while iteration-26's E7 wrote `high` at `D = 2`.

### 16.1 Per-rung rows (same benchmark version only)

| Anchor | 1017 `high` | 1017 `max` | Interval / separation |
|---|---|---|---|
| AA Index v5 (USD/task; output tokens) | 28.6 (0.46; 134M) | 32.6 (0.60; 174M) | none |
| AA Terminal-Bench 4.0 | 28.8 | 33.8 | none |
| **AA-Briefcase v1.1** | 1415.70 (1405.12–1425.98) | 1570.42 (1560.41–1580.42) | 95% intervals, **disjoint** (155 Elo) |
| GDPval-AA v2.1 | n/p | 1745.77 (1724.98–1766.56) | `max` only |
| AutomationBench-AA | 68.5 | 66.6 | none; `high` ahead — UNRESOLVED |
| GDP.pdf · MMMU-Pro | 14.2 · 79.7 | 17.2 · 80.6 | none |
| Omniscience v1.1 (index; hallucination) | 1.5; 61.2% | 0.9; 64.1% | none |
| HLE, CritPt, SciCode, AA-LCR | n/p | 43.3, 24.0, 55.9, 82.7 | `high` row missing |
| **Vals TB 4.0 effort chart** (avg@3, ±1 SE) | 17.2 ±1.01 (low 16.2 ±2.67) | 35.4 ±4.4 | ~4 SE; **revision unconfirmed** |
| Arena Agent (10 Nov) · DeepSWE (benchlm, 10 Nov) | no row | one `(Max)` / `max reasoning` row | n/p at `high` |

Cost and speed (AA, 1017): `max` USD 0.60 per task, 16.3 min, 142 tok/s, 49.4 s to the first answer token; `high` USD 0.46, 12.6 min, 146 tok/s, 23.7 s; non-reasoning USD 0.43, 8.3 min, 1.3 s (Index 18.5). `max` costs +USD 0.14 (+30%) and +30% output tokens over `high`, about 0.6% of the USD 100 cap per AA task. Vals (effort chart, same unconfirmed revision): USD per test 0.47 / 0.50 / 0.77 (`low` / `high` / `max`), output tokens 50.7k / 50.7k / 76.5k, reasoning tokens 152k / 183k / 214k, p50 latency 1558 / 2194 / 2756 s.

### 16.2 What the rows support

Supports `max`: AA-Briefcase (disjoint intervals), the Vals chart (direction only), and — without intervals — the AA Index, AA TB 4.0 and GDP.pdf. Supports `high`: only AutomationBench-AA (68.5 vs 66.6, no interval), which is UNRESOLVED. Equal within noise: Omniscience v1.1, MMMU-Pro. Missing at `high`: GDPval-AA, HLE, CritPt, SciCode, AA-LCR, Arena Agent, DeepSWE. Every DeepSeek placement in Step 4-OC rests on `max`-rung figures.

### 16.3 The vendor curve and the Vals chart's status

The V4.1-Flash paper (§4c) is vendor, tier C, own-model, and was measured before the served 1017 build; it can pick a rung, never override independent per-rung rows. The Vals chart's model key is `deepseek/deepseek-v4.1-flash` with no revision; its `max` (35.4) matches neither Vals' table row for the earlier revision (19.70) nor the one for 1017 (31.82). It is therefore a note that supports a direction and never the deciding anchor.

### 16.4 GLM-5.3 and GLM-5.3-Flash

GLM-5.3 (A1-OC only): AA `low` vs `max` — Briefcase 1185 (1176–1194) vs 1503 (1495–1512), GDPval-AA 1333 (1313–1354) vs 1657 (1638–1676), disjoint; Index 23.1 (USD 1.57) vs 31.7 (USD 5.01). **Note only:** the Vals chart has GLM-5.3 `low` 33.3 ±1.75, `high` 43.4 ±2.02, `max` 37.4 ±2.02 — `high` above `max` by about 2 combined SE; A1-OC still writes `max`. GLM-5.3-Flash has **no per-rung data** (AA: one unlabelled row, Index 27.8, USD 0.58, 124M tokens; Vals and Arena: none); its `max` at `D ≥ 2` is a convention shared with GLM-5.3.

### 16.5 Decision and what moved

E7 is two rungs for DeepSeek V4.1 Flash: `D ≤ 1` `low`, `D ≥ 2` `max`; `high` stays in the variants table as offered and is never emitted. This **reverts the iteration-26 rule** (`D = 2` `high`) and restores the pre-iteration-26 behaviour for DeepSeek. No Step 4-OC row or pair moved (the evidence was already `max`-rung); nine goldens moved in effort only: `b1`, `b2`, `c1`, `e1`, `f1`, `m1`, `n1`, `r1`, `u1`. `derive_opencode_rows.py` now reads the Vals TB 4.0 anchor for `agentic-code`; in iteration-28 that anchor was in the evidence file but not in `TAGS`, so the "Vals TB 4.0 31.8" wording was evidence-cell text, not a derivation input. Adding it moved no band (MiMo-V2.6-Pro 0.77, DeepSeek 0.65, GLM-5.3-Flash 0.57).

**Open items.** (1) The Vals chart's revision. (2) Per-rung data for GLM-5.3-Flash. (3) GLM-5.3 `high` vs `max` on Vals (A1-OC unchanged). (4) AutomationBench-AA `high` ≥ `max` has no interval.

**Sources (read 2026-11-11/12).** artificialanalysis.ai/models/{deepseek-v4-1-flash-1017, -1017-high, -1017-non-reasoning, glm-5-3, glm-5-3-low, glm-5-3-flash} (embedded model data and summaries) · vals.ai/benchmarks/terminal-bench-4 (table updated 11/9/2026; Reasoning Effort chart, graphDate 2026-11-09) · arena.ai/leaderboard/agent (Nov 10, 2026) · benchlm.ai/benchmarks/mercordeepswe11 (mirror, 10 Nov capture).


---

## 17. Iteration-32 — the 17 November 2026 OpenCode-side refresh (Qwen4 Max, Hy4, the Arena column, the free lane)

Go page, Go's `/inference/go/v1/models` catalogue, the models.dev `opencode-go` entries, the Console/Zen
models page and the live `opencode.ai/inference/v1/models` endpoint were all re-read **2026-11-17**. The
30 Nov 2026 time-boxed facts (Argon half price and cap, Opus 4.8 `/fast`) were
deliberately **not** processed — that refresh is for 1 Dec.

### 17.1 Go catalogue changes since 11 Nov

| Item | Before (11 Nov) | After (17 Nov) | Source |
|---|---|---|---|
| Qwen4 Max | — | **on Go** (`qwen4-max`, `alibaba/qwen4-max`, released 2026-11-16) | Go page + `/v1/models` + models.dev |
| Hy4 flash Free | — | **on Go** (`hy4-flash-free`, `tencent/hy4-flash`, released 2026-11-16), unlimited | Go page + `/v1/models` |
| Grok 4.6, Kimi K2.6, MiniMax M2.7, Big Pickle, LL Alpha Free, Exo Free, Jev 1.13, Nemotron 3 Ultra / 3.5 Lightning / 3.5 Super VL Free | on the never-selected record | **left Go** (Grok 4.6 / Kimi K2.6 / MiniMax M2.7 / Jev 1.13 / the Nemotron trio remain on Console/Zen) | Go page + `/v1/models` |
| MiniMax M3 pricing | 0.30/1.20 flat | context-tiered: > 512K doubles (0.60/2.40) | Go page |
| Qwen3.7 Plus context | ≤ 256k (read as the tier boundary) | Go catalogue limit is 1M; 256k is only the price-tier boundary | `/v1/models` |
| Qwen3.8 Max context | 984k (AA figure) | Go catalogue says 1M (AA listing still 984k) | `/v1/models`, models.dev |
| MiMo-V2.5 / MiMo-V2.5-Pro | on Go | **left Go**: absent from the Console Go model table, the `/v1/models` catalogue and the Go privacy table; `mimo-v2.5-free` is absent from Zen's free list and live endpoint too | Console Go table + `/v1/models` + Go privacy table, Zen page + `/inference/v1/models` (all read 17 Nov) |
| Plans | Go USD 10/month, Go Plus USD 40 | unchanged; **new Go Teams** USD 20/member/month (per-model limits USD 5 above Go). Routed plan stays Go; 5-hour 20% / weekly 50% / monthly 100% unchanged | Go page |
| DeepSeek peak hours | 01:00–04:00 and 06:00–10:00 UTC Mon–Fri | unchanged | Go page |

All 19 pool models keep their cap, price, context, effort variants, image input, training status
and peak rules (the Go privacy table, read 17 Nov, agrees with 11 Nov: Muse Spark = trains; all other
paid pool models = not trained on).

### 17.2 The two new models (rows at the rung the router would emit)

Both launched 2026-11-16 on Go; single revision each; rated on independent rows (the Qwen3.8 Flash
precedent says a model with no independent row for the served revision stays unrated — the converse
applies here).

**Qwen4 Max** (`low`/`high`/`xhigh` + toggle + token budget; emit `xhigh` — AA's 16 Nov changelog entry ("Intelligence Index: 43") names **no rung**, so the rung is `n/p` by the Hy4 precedent; the Arena row is the "(xHigh)" one). Go: cap USD 15, 1.50/4.50, cached read 0.075,
1M context (AA lists 984k), output 262144, text+image+video, not trained on.

| Row | Value | Source |
|---|---|---|
| AA Intelligence Index v5.0.1 | 43 (USD 3.27/task) | artificialanalysis.ai comparison `qwen4-max-vs-tencent-hy4`, read 17 Nov |
| AA-Briefcase v1.1 | 1686 | same page |
| AutomationBench-AA | 72.6 | same page |
| Terminal-Bench 4.0 | 48.5 | same page |
| FrontierCode-AA 2.0 | 26.5 | same page |
| AA-Omniscience v1.1 | 28 | same page |
| GDP.pdf | 26.2 | same page |
| HLE-Diamond | 44.9 | same page |
| CritPt v2 (hard) | 43.0 | same page |
| Terminal-Bench-Science 0.1 | 23.3 | same page |
| Vals TB 4.0 | 48.48 | vals.ai/benchmarks/terminal-bench-4, read 17 Nov |
| Arena Agent (13 Nov snapshot) | 7.46 ±1.34 at USD 1.46 p50, "(xHigh)" row, **Preliminary** | arena.ai/leaderboard/agent |

AA's 16 Nov changelog entry states only the II 43 headline; nothing beyond the comparison page's values is
transcribed. Qwen4 Max **dominates Qwen3.8 Max** (43 vs 34 on the v5 Index at 3.27 vs 10.02; TB 4.0
48.5 vs 39.0; Briefcase 1686 vs 1621).

**Hy4** (`none`/`high`; emit `high`, its only reasoning rung). Go: `hy4`, Tencent proprietary (closed),
cap USD 60, 0.834/2.501, 1M context (input 983010 / output 65536), text+image, not trained on.

| Row | Value | Source |
|---|---|---|
| AA Intelligence Index v5.0.1 | 35 (USD 1.03/task), **rung n/p** (AA labels none) | artificialanalysis.ai/models/tencent-hy4, read 17 Nov |
| AA-Briefcase v1.1 | 1446 | comparison page |
| AutomationBench-AA | 65.6 | comparison page |
| Terminal-Bench 4.0 | 37.4 | comparison page |
| FrontierCode-AA 2.0 | 31.4 | comparison page |
| AA-Omniscience v1.1 | 5 | comparison page |
| GDP.pdf | 21.6 | comparison page |
| HLE-Diamond | 32.7 | comparison page |
| CritPt v2 (hard) | 39.0 | comparison page |
| Terminal-Bench-Science 0.1 | 12.9 | comparison page |
| Vals TB 4.0 | 39.39 (rung n/p) | vals.ai, read 17 Nov |
| Arena Agent (13 Nov snapshot) | 5.67 ±1.25 at USD 0.55 p50, **Preliminary** | arena.ai |

Because Hy4's AA/Vals/Arena rows carry **no rung label**, they are `n/p` at the rung the line writes for
the **badge** table (the GLM-5.3-Flash workflow-cell precedent) but they do feed the Step 4-OC consensus
(as GLM-5.3-Flash's unlabelled rows do). AA tested Hy4 with reasoning on (its page marks it a reasoning
model and lists no separate non-reasoning row), which is consistent with the `high` row but is not
published as such — hence `n/p`, not a guess.

### 17.3 Rating, tiers and the derive output

- Both models are **rated** (independent rows at the served revision). Qwen4 Max is premium-class by cap
  pressure (USD 1.46 p50 ÷ USD 15 cap ≈ 9.7% per task — the BUD1 premium band) and Hy4 budget-class
  (USD 0.55 ÷ USD 60 ≈ 0.9% — the budget band), so Qwen4 Max joins tier **P** and Hy4 tier **B**.
- `derive_opencode_rows.py` with Hy4 in `ROUTABLE`: **agentic-code** and **terminal-tool** — Hy4 1.00
  (n=3: AA TB 4.0 1.00, Arena 1.00, Vals TB 4.0 1.00), MiMo-V2.6-Pro 0.63, DeepSeek 0.53, GLM-5.3-Flash
  0.49. Hy4 is top-2 of the budget tier on three independent evaluators, so the new-model rule puts it in
  those two pairs: **Hy4 · MiMo-V2.6-Pro** (both columns; GM1 overlays Argon at `D = 3` / `R = 3` and the
  row's former `#1` (Hy4) becomes `#2`). No other row moved: deep-reasoning, science, doc-data stay
  MiMo-V2.6-Pro · DeepSeek; knowledge-work stays DeepSeek · MiMo-V2.6-Pro; workflow-automation stays
  GLM-5.3-Flash · DeepSeek; long-context, research-synthesis and the `D ≤ 1` row unchanged.
- Qwen4 Max is rated but **not emitted**: it is not a BUD1 budget name and A1-OC does not name it. Its
  natural A1-OC slot is `knowledge-work` (Briefcase 1686 > Qwen3.8 Max 1621 > DeepSeek 1570) — that swap
  and the possible demotion of Qwen3.8 Max to dominated are **judgement calls**, listed in the PR.

### 17.4 Badge consequence of the pair change

With Hy4 as OpenCode `#1` on `agentic-code` / `terminal-tool`, the `D = 2` badge cell loses its
rung-matched OpenCode row (Hy4's rows are `n/p` at the rung the line writes), so the cell falls to
the SM1 default, OpenCode (iteration-40: no dollar comparison with Claude), and **gains the dagger** (the same shape
as the workflow-automation cell). Side stays OpenCode (SM1); `D = 3` / `R = 3` cells unchanged. The
dagger flips four goldens to `low-confidence` (`b1`, `b2`, `o2`, and the new `ter1`). The GM1 overlay
changes `#2` in `c2`, `c3`, `d1`, `v1` to Hy4 and `#1` in `p1` to Hy4.

### 17.5 Arena refresh — one snapshot, 13 Nov 2026

Whole column refreshed (values, ± ci, p50 costs) from the Agent Arena page headed "Nov 13, 2026"
(read 17 Nov). Cost/task P50 → tasks/month = round(cap ÷ cost): MiMo-V2.6-Pro 0.16 → 94 · GLM-5.3 0.95 → 16 ·
Kimi K3 0.91 → 16 · Grok 4.7 3.35 → 4 · Muse Spark 1.3 0.46 → 130 · GLM-5.3-Flash 0.14 → 429 · MiMo-V2.6-Flash 0.08 → 750 ·
DeepSeek 1017 0.14 → 714 · GPT 6 Luna 0.08 → 188 · Qwen3.8 Max 1.22 → 12 · MiniMax M3 0.35 → 171 · Qwen3.7 Plus 0.18 → 333 ·
Claude Haiku 5.5 0.09 → 167 · Gemini 4 Argon 0.68 → 44 (≈ 20 at list prices) · Kimi K3.1 Pro 1.12 → 13 · Hy4 0.55 → 109 ·
Qwen4 Max 1.46 → 10. Net improvement moved too (Opus 5.5 18.19, Sonnet 5.5 15.29, Argon 10.00, Hy4 5.67,
Qwen4 Max 7.46, MiMo-V2.6-Pro 1.50, DeepSeek 1.13, GLM-5.3-Flash 3.70, …); the 10 Nov rows are gone from the
anchor and are never compared with these.

### 17.6 AA rows and product claims re-checked

- **Gemini 4 Argon (Medium): II 48** (AA changelog 2026-11-13). E11's "medium has no independent figure"
  is stale; the router keeps writing `high` (every GM1 and badge figure is a `high`-rung one — the
  evidence rung). Whether `medium` (Google's default, 48 vs high 50, no published interval) should become
  the emitted rung is a judgement call, listed in the PR.
- **DeepSeek V4 Pro 0813 (High): II 21** (AA changelog 2026-11-13) — the Max row (36) still dominates it;
  E6 unchanged.
- **MECH1 premise verified**: opencode.ai/docs/agents (read 17 Nov) — subagents (`primary`/`subagent`/
  `all`), per-agent models with `#variant`, built-ins `build`/`plan`/`general`/`explore`; v2.3.0
  (2026-11-13) made subagents run in the background by default. **No workflow runtime** (no scripted
  many-agent workflow like Claude Code's `ultracode`); the only later release is process-daemon v0.6.0
  (16 Nov, not the agent). `variant_cycle` and the effort-variant lists are unchanged (Go `/v1/models`
  re-read 17 Nov).

### 17.7 Free lane (17 Nov)

- **Go adds Hy4 flash Free** (`tencent/hy4-flash`): unlimited, no training, 1M context
  (983040 / 65536), `none`/`high`, image input — unmeasured, never selected (FR1).
- **Console/Zen adds** Inkling 2 Small Free (may train; no EU/IS/LI/NO/CU/IR/KP/RU/UA/VE) and
  Flint 40B Free (may improve the model); **Crouton Alpha Free deprecated 9 Nov** and
  Pulse Alpha Free 6 Nov (gone).
- **The free twins' context windows are no longer `n/p`**: the live models endpoint
  (`opencode.ai/inference/v1/models`, read 17 Nov) gives `glm-5.3-flash-free` and
  `deepseek-v4.1-flash-free` 200k context / 32k output (the paid Flash is 1M);
  `minimax-m3.1-flash-free` is absent from that endpoint (`n/p`).
- **LongCat 2.5 Free** carries a 100 requests/day limit (no training, hosted in China; the 11 Nov
  read already had it — not new).
- MiniMax M3.1 Flash Free is **in Zen's deprecation table dated 17 Nov 2026** and absent from the live
  `/v1/models` endpoint — it is no longer a live twin (FR1's twin list drops it). Its paid Go listing
  (USD 20 cap) is unchanged and stays never selected.
- MiMo-V2.6-Flash Free: Zen's free list says the free time is "to collect feedback", and the page's
  privacy exceptions no longer name it as training — the old "trains on prompts" clause
  in FR1 is stale (page change, 17 Nov read); it stays unmeasured and never selected.

**Sources (read 2026-11-17).** opencode.ai/docs/go and /console/models · opencode.ai/inference/go/v1/models
and /inference/v1/models · models.dev/providers/opencode-go · opencode.ai/docs/agents ·
github.com/anomalyco/opencode releases + CHANGELOG (v2.3.0, 13 Nov) ·
artificialanalysis.ai/models/comparisons/qwen4-max-vs-tencent-hy4, /models/tencent-hy4, /models/qwen4-max,
/changelog · vals.ai/benchmarks/terminal-bench-4 · arena.ai/leaderboard/agent (header "Nov 13, 2026").

---

## 18. Iteration-32 record for iteration-33 — the cap model, GLM-5.3's cap, the 30 Nov items

Three facts checked on 17 Nov and recorded here **without changing any rule text** (the rewrite is
iteration-33's; CONTRIBUTING §2 scope).

### 18.1 The paid allowance is shared, not per model (verified fact, 17 Nov)

The Go page's Usage limits section, verbatim: "The paid models you use on Go **share one allowance**. On Go
Teams, each member has their own allowance across models." · "The **5-hour limit** is 20% of your monthly
allowance… The **weekly limit** is 50% of your monthly allowance. It resets on Monday at 00:00 UTC." ·
"**Switching models draws from the same allowance.** If you reach a limit, you can use a free model or turn
on Extra Usage…" · "Each model's monthly limit shows how much usage your plan covers **if you use only that
model over the month**. For example, $1.50 of usage on a model with a $15 limit uses 10% of your monthly
allowance." (opencode.ai/docs/go, read 2026-11-17; corroborated by `go.monthly_usage` in the
`/inference/go/v1/models` catalogue, same date.)

So a model's "cap" is a **weight** on one shared monthly allowance; the 5-hour and weekly windows sit on the
shared allowance too. The skill's per-model reading is dated to the 6 Oct page state (benchmarks §1,
"per model, not shared", read 6 Oct) — a documented page change. Rule text this invalidates (listed, **not
rewritten** until iteration-33): **CAP1**'s paid-exhaustion chain (when the shared allowance is out, every
paid model is out at once; only the Zen free twins, Rule FR1, or Extra Usage continue); the **SKILL.md intro
line** "each Go model's **own** dollar cap … 5-hour window = 20% of a model's cap, weekly 50%"; **GM1**'s
"its Go cap is USD 30 … it buys about 44 real agent tasks a month" framing (the USD 30 behaves as a
30-weight of the shared allowance, not a private purse). BUD1's tier membership is unaffected. The README/README.tr tier paragraph restates the intro line ("each
Go model has its *own* monthly dollar cap") and gets the same rewrite in iteration-33.

### 18.2 GLM-5.3's monthly limit: the two Go sources disagree (recorded, pool keeps USD 15)

- `opencode.ai/inference/go/v1/models` (read 2026-11-17): `go.monthly_usage` for `glm-5.3` = **100**
  (go-plus 200, go-teams 105) — the same shape as DeepSeek's 30 Oct raise.
- `opencode.ai/console/go` limits table (read 2026-11-17): GLM-5.3 monthly limit "Go: **$15**; Go Plus:
  $120" — and GLM-5.3 is the only model where the table disagrees with the catalogue (every other pool
  model matches, e.g. DeepSeek 1017 $100/$200, Hy4 $60/$240, Argon $30/$120).

Conflict → per the standing rule, the pool table keeps **cap USD 15** (read 10–11 Oct/Nov) and the tasks/mo
16 stays (15 ÷ 0.95). The catalogue's 100 is recorded here for iteration-33, which should re-read both
sources before changing the pool table; A1-OC's "about 3–8% of its monthly cap" band and the "~13% of its
cap per AA task" note are computed off 15 and stay.

### 18.3 The 30 Nov time-boxed items — nothing new on the page (17 Nov)

- Gemini 4 Argon: the Go page prints only "The 50% discount applies through November 30, 2026" — the cap
  after 30 Nov is still not stated. The catalogue carries `gemini-4-argon` at `monthly_usage.go = 30` with a
  price multiplier `date >= 2026-12-01, factor 2` (list prices 2/10/0.1), consistent with SKILL.md. No text
  change; Argon's cap-after-30-Nov stays `n/p` for 1 Dec.

## 19. Iteration-33 — the shared allowance in the rules, GLM-5.3's limit, PO1 in code (17 November 2026)

Rule text rewritten from §18.1's verified fact: SKILL.md intro, **CAP1** (the per-model exhaustion chain is gone —
switching paid models never gets past a Go limit; what helps is a Zen free twin (FR1), Extra Usage, paid from
credit, or the Claude line), **GM1** (USD 30 is Argon's weight on the shared allowance; rows unchanged), FR1's
pointer, the pool-table header, a Go Plus note, Step 7 rule 11, README / README.tr / `docs/how-it-works.md` /
`claude-ai/instructions.tr.md`. BUD1, SM1, E7 and the confidential default are untouched.

### 19.1 Sources (all public, no login)

- `opencode.ai/console/go` limits table ("Relative request allowances": `Est. requests / 5 hr`, `Monthly limit`,
  Go and Go Plus), read **twice**, 14:11 and 14:22 UTC, each time in the collapsed view (12 rows) and the
  expanded one ("View all 32 models" → "32 of 32 models shown"). FAQ: allowances are "counted over five-hour,
  weekly and monthly windows, and allowances vary by model. When you reach a Go limit, you can keep using the
  free models." With credit added and Extra Usage on, "Once you reach your Go limits, requests use your credit
  instead of stopping" (that costs money). Plans: Go USD 10/month, Go Plus USD 40/month.
- `opencode.ai/inference/go/v1/models` (`go.monthly_usage`), read once, 14:13 UTC.
- Account console: its Limits panel shows three plan-level bars (Rolling, Weekly, Monthly) and no per-model bar
  (the coordinator's reading, 17 Nov). No account figure is recorded anywhere in this repo.

### 19.2 GLM-5.3's monthly limit — the sources now agree: USD 100

| Reading (17 Nov 2026, UTC) | View | Est. requests / 5 hr (Go; Go Plus) | Monthly limit (Go; Go Plus) |
|---|---|---|---|
| console, 14:11 | collapsed | 1,320; 2,640 | USD 100; 200 |
| console, 14:11 | expanded | 1,320; 2,640 | USD 100; 200 |
| catalogue, 14:13 | `go.monthly_usage` | — | 100; 200 (go-teams 105) |
| console, 14:22 | collapsed | 1,320; 2,640 | USD 100; 200 |
| console, 14:22 | expanded | 1,320; 2,640 | USD 100; 200 |

Earlier the same day the console showed USD 15 (§18.2: "Go: $15; Go Plus: $120"; a collapsed-view reading by the
coordinator: 198 requests, USD 15). 1,320 ÷ 198 = 6.67 = 100 ÷ 15, so the request estimate moved with the weight:
the console caught up with the catalogue. With both sources agreeing on four readings (CONTRIBUTING §1), the pool
table now carries **USD 100** and **105 tasks/mo** (100 ÷ Arena p50 0.95); A1-OC's cost clause says GLM-5.3 costs
about 1% of the allowance per real agent task (the "3–8%" band was computed off 15). **Consequence not acted on:**
at 105 tasks/mo GLM-5.3 is budget-class by cap pressure (MiMo-V2.6-Pro 94, Hy4 109). BUD1 keeps tier P by name;
`check_opencode_pool.py` lists it in `PREMIUM_ABOVE_BOUND` instead of failing its ≤ 35 bound. Whether the best
open coder joins the budget tier is a routing-rule change for its own iteration (judgement call).

The same clause had "Grok 10%"; Arena's 13 Nov p50 (USD 3.35 ÷ 15) gives about 22% — corrected.

### 19.3 A second cost proxy: Go's `Est. requests / 5 hr`

Go's own estimate of how many requests fit in one 5-hour window (= 20% of the allowance) when spent on that
model alone, so the share of the allowance per request = 20% ÷ that figure. **Caveat:** Go's "typical" request
has no published token mix; real agent requests are heavier, and a verbose model pays for its tokens, which a
per-request figure does not see. `tasks/mo` (Arena p50 per real agent task) is unchanged and stays PO1's metric.

| Model | Go limit | Est. requests / 5 hr (Go; Go Plus) | % of allowance per typical request | tasks/mo (Arena) |
|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 | 100 | 43,300; 86,700 | 0.0005% | 714 |
| MiMo-V2.6-Flash | 60 | 30,100; 60,200 | 0.0007% | 750 |
| GLM-5.3-Flash | 60 | 6,320; 18,900 | 0.003% | 429 |
| MiMo-V2.6-Pro | 15 | 3,260; 13,000 | 0.006% | 94 |
| Hy4 | 60 | 2,710; 10,800 | 0.007% | 109 |
| Gemini 4 Argon | 30 | 566; 2,260 | 0.035% | 44 |
| GLM-5.3 | 100 | 1,320; 2,640 | 0.015% | 105 |
| Qwen4 Max | 15 | 463; 1,850 | 0.043% | 10 |
| Grok 4.7 | 15 | 169; 676 | 0.12% | 4 |
| Qwen3.8 Max | 15 | 162; 647 | 0.12% | 12 |
| Kimi K3.1 Pro | 15 | 147; 588 | 0.14% | 13 |
| Kimi K3 | 15 | 98; 392 | 0.20% | 16 |
| GPT 6 Luna | 15 | 4,230; 16,900 | 0.005% | 188 |
| Muse Spark 1.3 Contributor | 60 | 45,300; 90,600 | 0.0004% | 130 |

The two proxies agree on the budget tier's broad order and **disagree on two adjacent pairs** — DeepSeek vs
MiMo-V2.6-Flash and MiMo-V2.6-Pro vs Hy4 — neither of which is a PO1 tie today. Argon draws about 6× the allowance
of MiMo-V2.6-Pro per request (566 vs 3,260) and about 2× per real task (44 vs 94 tasks/mo); Step 7 rule 11 now
names the per-request ratio, labelled a proxy. Go Plus raises each limit 2–4× (×4 for the USD 15 models, Argon and
Hy4; ×3 for GLM-5.3-Flash; ×2 for DeepSeek, GLM-5.3 and MiMo-V2.6-Flash).

### 19.4 PO1 in code (`scripts/derive_opencode_rows.py`)

PO1 said "most cap-efficient model inside the leading band first at `D ≤ 2`, `R ≤ 2`", but the script printed the
band in consensus order and never applied it. Now `quality_order` puts the model that may lead (≥ 2 anchors)
first, then the higher consensus, and the right-hand column keeps that order. In the left column the leader stays
first only if its lead over the other model is a **BD1 direction read head-to-head** on the tag's anchors that
rate both: nothing disagrees, and either one anchor shows disjoint published intervals (Arena `ci_pm`, the Elo
boards' `ci_95`) or two anchors agree. Otherwise the two are tied and the more cap-efficient one (`tasks/mo`) goes
first. `check_opencode_pool.py` now fails when the table's order differs from the derived one, and it runs the
script's five synthetic `--selftest` cases. Membership is unchanged (still the top-4 consensus check).

| Row (column) | before | after | why |
|---|---|---|---|
| `workflow-automation` (`R ≤ 2`) | GLM-5.3-Flash · DeepSeek | **DeepSeek · GLM-5.3-Flash** | the one anchor rating both (AutomationBench-AA) has DeepSeek ahead; GLM-5.3-Flash's ITBench / EnterpriseOps-Gym have no DeepSeek row |
| `research-synthesis` (`R ≤ 2`) | MiMo-V2.6-Pro · GLM-5.3-Flash | **GLM-5.3-Flash · MiMo-V2.6-Pro** | one shared anchor (Omniscience v1 8.4 vs 7.5); the hallucination row has no GLM-5.3-Flash value |
| `doc-data-understanding` (both) | MiMo-V2.6-Pro · DeepSeek | **DeepSeek · MiMo-V2.6-Pro** | DeepSeek is the consensus leader (MMMU-Pro + GDP.pdf); the one shared anchor (GDP.pdf 19 vs 17) favours MiMo-V2.6-Pro — a tie |
| `long-context` (`R ≤ 2`) | GLM-5.3-Flash · MiMo-V2.6-Pro | unchanged | split 1–1 (AA-LCR vs MLCR-AA) → cap-efficient first; the code now reproduces the table |
| `agentic-code`, `terminal-tool` | Hy4 · MiMo-V2.6-Pro | unchanged | three agreeing anchors, Arena with disjoint intervals |
| `deep-reasoning`, `science` | MiMo-V2.6-Pro · DeepSeek | unchanged | HLE + CritPt; SciCode + CritPt (SciCode is under review — without it `science` would tie and flip to DeepSeek first) |
| `knowledge-work` | DeepSeek · MiMo-V2.6-Pro | unchanged | GDPval-AA and Briefcase, disjoint 95% intervals |

Badge sides are unchanged; the evidence text of the `workflow-automation`, `research-synthesis` and
`doc-data-understanding` cells now names the new `#1`. Goldens `m1`, `x1` and `r1` move. Not changed, recorded:
on `doc-data-understanding` Hy4 has the best budget GDP.pdf (21.6, one anchor, rung n/p) and ties DeepSeek's
consensus score, so the script's own partner would be Hy4, not MiMo-V2.6-Pro.

### 19.5 Arena label check (17 Nov, 14:26 UTC)

`arena.ai/leaderboard/agent`, all 65 models: the page is still headed **Nov 13, 2026**, and Hy4 still reads
"Tencent · Proprietary · **Preliminary**", 5.67% ±1.25% at USD 0.55 p50 (23,160 sessions). No change.

## 20. Iteration-34 — two re-reads, no change (17 November 2026)

Public pages, no login, read once each on 17 Nov 2026 (browser clock 19:13 UTC; the §19.5 Arena read was at 14:26 UTC).

- **Hy4, Arena Agent** (`arena.ai/leaderboard/agent`, "View all 65 models"): the page is still headed **Nov 13, 2026**;
  Hy4 still reads "Tencent · Proprietary · **Preliminary**", 5.67% ±1.25% at USD 0.55 p50, 23,160 sessions.
  Still Preliminary. No change to SKILL.md or the evidence JSON.
- **SciCode** (`artificialanalysis.ai/evaluations/scicode`): the page still carries the **Under review** tag (and
  **Legacy**): "SciCode is under review following an independent audit of the dataset"; AA is reviewing SciCode-Verified's
  findings and "will re-run all relevant models" if it adopts a corrected dataset. Still under review. No change; the
  `science` row keeps SciCode out (`derive_opencode_rows.py` not re-run, no row moves).

---

## 21. Iteration-37 — the GLM re-check (19 November 2026)

Lead: a post said OpenCode changed something about GLM on Go; verified on OpenCode's public pages only
(no X/Twitter read). All reads 19 Nov 2026 (UTC times in the evidence JSON `iteration_37`); each page
fetched once, the console twice. Two facts found; the pool table, tiers, Step 4-OC rows and `tasks/mo`
are unchanged.

### 21.1 GLM-5.3's higher-limits window — time-boxed, pool unchanged

The console table (read 05:19 and again 05:29 UTC, ≥10 minutes apart — all GLM rows stayed),
`/inference/go/v1/models` and docs/go agree: GLM-5.3's monthly limit is now **Go USD 500 / Go Plus
1000** (go-teams 505; was 100/200/105 on 17 Nov, §19.2) and `Est. requests / 5 hr` is **6,600 / 13,200**
(was 1,320 / 2,640) — a ×5 window; 6,600/1,320 = 500/100, so the request estimate moved with the weight.
docs/go, verbatim: "Higher usage limits apply through November 22, 2026." The pool keeps **USD 100 / 105
tasks/mo** — the standing value both sources settled on 17 Nov — and the dated note stays here and in the
evidence JSON `iteration_37` only: the coordinator's call for this iteration is that a dated limit window
does not go into the rules, so the A1-OC one-liner first added with this section was removed again the same
day (ITEM 4). The 1 Dec refresh re-reads console + catalogue for the revert value
(100 expected; if 15 or anything else, a pool-table change for that iteration). Prices, privacy,
variants and modalities are unchanged.

### 21.2 The GLM free twin is gone — FR1's twin list corrected

`glm-5.3-flash-free` is **deprecated**: docs/zen's deprecation table carries the row
"GLM-5.3-Flash Free | November 18, 2026", the free-models list no longer names it, and the live
`/inference/v1/models` endpoint (89 models, read 05:21 UTC) no longer lists it — while
`deepseek-v4.1-flash-free` is still there, free. The MiniMax M3.1 Flash Free precedent's shape
(deprecated 17 Nov, §17.7). models.dev's `opencode` provider still lists the twin — a stale snapshot
(it also lists deprecated glm-4.6 / 4.7 / 5). FR1 now names the one live Zen twin and carries the
deprecation parenthetical; `routing_policy.json` (`rule_blocks.blocks.FR1` verbatim,
`free_lane.twins` entry removed, `twins_note` extended) and the TR mirror follow. No eval changes:
no golden names `glm-5.3-flash-free` (the CAP1/FR1 eval names `deepseek-v4.1-flash-free`, still
live), and CAP1's "a Zen free twin (FR1)" stays true.

### 21.3 Recorded, not acted on (19 Nov)

- GLM-5.3-Flash's catalogue modalities list **video input** today (catalogue, live endpoint,
  models.dev) where the pool note says "text + image"; whether video was listed on 17 Nov is not
  recorded, so whether-changed is UNVERIFIED. No router rule names video input, so the effect is nil
  either way; re-check at the next full refresh.
- **Gemini 4 Argon training check (§22):** confirmed `training: false` on Go (the temporary iteration-37 NC1 gate was removed in iteration-62; Argon is open by default under GM1).
- New on the Go table, none a GLM or a pool model: Beam Free, Iceman Contributor Free, LongCat-2.0,
  Hy3, Step 5 Preview, GPT-5.6 Luna (never-selected / unmeasured lane). OpenCode's changelog 18 Nov
  (v2.3.2 / v2.3.1) has no GLM or Go-limits entry; opencode.ai/blog does not exist (404).

---

## 22. Iteration-37 (continued) — Gemini 4 Argon Go check (19 November 2026; superseded in iteration-62)

Reads (each fetched once, 19 Nov 2026): docs/go's privacy table (≈05:46 UTC), the Go catalogue
`/inference/go/v1/models` (05:47:36), `console/go` (≈05:48), models.dev `opencode-go` (05:47), docs/zen
(≈05:49). Times in the evidence JSON `iteration_37`.

### 22.1 The two sources

- **Go route confirmed:** `opencode-go/gemini-4-argon` has `"training": false` in the Go catalogue (no Contributor route exists).

### 22.2 Superseded in iteration-62

Iteration-37 temporarily gated Argon behind NC1 based on provider log duration; iteration-62 removed log-duration gates from the router entirely, restoring Argon to the default GM1 right-hand column for everyone (see §36).

### 22.3 Badge cells re-derived for the confidential case (no Argon on the line)

Existing rules only (B1, BD1, SM1, the rung rule; `n/p` is an answer; no number invented):

- **`agentic-code` / `terminal-tool`, `D = 3` at both R columns: Claude → OpenCode †.** The rival was Argon `high`
  (59.6 vs 57.1, 43.8 vs 25.7; R=3 lean TB 43.9 vs 57.1); the budget `#1` is Hy4, whose rows carry no rung label
  (n/p) — no comparable row survives, efficiency decides (USD 1.03 per AA task vs Sonnet `high` 1.64 / Opus `xhigh`
  3.46, both published).
- **`deep-reasoning`, `D = 2, R = 3`: OpenCode → Claude** (no dagger — a BD1 direction). The rival was Argon (Sonnet
  trailed 33.8/51.5 vs 56.7/52.5); vs MiMo-V2.6-Pro Sonnet leads both rows (33.8/51.5 vs 15.2/34.0). `D = 3, R ≤ 2`
  stays Claude: Opus 5.5 `xhigh` 64.0/67.5 vs MiMo-V2.6-Pro 15.2/34.0 — the direction widens, the side does not move.
- **`research-synthesis`, both `R = 3` cells: OpenCode † → Claude †.** The rival was Argon (19/21 vs 46, Argon led);
  vs MiMo-V2.6-Pro Sonnet leads both measures (19/21 vs −4.5/60.2% on v1.1) — one benchmark, a lean to Claude at
  `R = 3`; the cell keeps its †. `D ≤ 2/R ≤ 2` and `D = 3, R ≤ 2` stay OpenCode † (no direction; no Sonnet `xhigh`
  Omniscience row — efficiency).
- **`workflow-automation`: sides unchanged (all OpenCode †).** Evidence re-derived: at `D = 3`/`R = 3` the `#1` is
  GLM-5.3-Flash, whose AutomationBench-AA row carries no labelled rung (n/p) — efficiency decides.
- The read-only `D = 3` analysis paragraph: `agentic-code` → OpenCode † at both R columns (no comparable row);
  `deep-reasoning` → Claude (44.1 vs 15.2, 57.5 vs 34.0: the split becomes a direction);
  `science` keeps Claude.
- Claude's own cells are not widened or narrowed beyond what these re-derivations force.

### 22.4 Goldens (before → after, mechanical)

15 goldens re-derived from the new rule text, 2 kept with the auto-line text only (`w2`, `w3` keep Argon — NC1 is
stated in their prompts; the rule-11 line was updated; superseded in iteration-62). Pair/badge moves: `c2`, `d1` (Argon·Hy4 →
MiMo-V2.6-Pro·Hy4), `c3`, `v1` (Argon·Hy4 → Hy4·MiMo-V2.6-Pro; `v1`'s badge also moves Claude → OpenCode †),
`g1`, `j1`, `t1`, `fa1` (Argon·MiMo → MiMo-V2.6-Pro·DeepSeek `max`), `p1` (#2 Argon → GLM-5.3 `max`), `dr1`, `da1`,
`dg1`, `z1` (badge OpenCode → Claude; `z1`'s pair → MiMo-V2.6-Pro·GLM-5.3-Flash `max`), `w1`, `ar1` (Argon·GLM-Flash
→ GLM-Flash·DeepSeek). Evidence lines cite the budget rivals' published rows (HLE-Diamond 64.0/15.2, CritPt v2
67.5/34.0, Omniscience v1.1 19/21 vs −4.5/60.2%) or the efficiency fallbacks. The Gemini auto-line drops from every
confidential golden; the DeepSeek auto-line appears where DeepSeek joins the line. Grader self-test 49/49 after the
re-derivation; `p1` gains `allow_premium` (A1-OC's premium `#2` needs the stated shortfall its prompt carries).

### 22.5 Sources (19 Nov 2026)

opencode.ai/docs/go (privacy table, half-price callout, GLM limits callout) · opencode.ai/docs/zen (Privacy section,
free models, deprecation table) · opencode.ai/console/go (model table) · opencode.ai/inference/go/v1/models ·
models.dev/api.json `opencode-go`. Recorded in `skill/opencode-evidence.json` → `iteration_37`.

---

## 23. Iteration-38 — the tool gate: the Claude models Go serves (19 November 2026)

Read once each, 19 Nov 2026: the Go models endpoint, opencode.ai/docs/go, models.dev/api.json,
opencode.ai/docs/agents, opencode.ai/docs/providers. Two facts, both for the new TG1 gate.

### 23.1 Go serves one Claude model: Claude Haiku 5.5

`/inference/go/v1/models` returns 32 ids; the only Claude-family id is `claude-haiku-5-5`.
docs/go's privacy table carries one Claude row ("Claude Haiku 5.5 — 30 days"), and models.dev's
`opencode-go` provider (42 models) agrees. **Sonnet 5.5, Opus 5.5, Opus 4.8, Fable 5.2 and
Mythos 5.2 are not served**, so a task that must run *on* one of them cannot execute on the Go
arm — TG1's case (a). The converse matters too: "fresh Claude Haiku 5.5 subagents" is **not** a
gate case. Pool table, tiers, Step 4-OC rows and `tasks/mo` are unchanged.

### 23.2 A subagent runs on `provider/model`

docs/agents: a subagent "uses its configured model, or inherits the parent session's model when
none is configured", and the `model` field is `provider/model` (the page's own example is
`anthropic/claude-sonnet-5-5#high`). docs/providers' troubleshooting names the failure mode
"Model unavailable: provider/model — the provider is inactive, the model ID is absent or
disabled". A model is reachable only through a provider that serves it, so on the Go pool alone
no subagent starts on a Claude model Go does not serve. Recorded for **the Go pool only** —
nothing is claimed about another provider in the same install.

### 23.3 Sources (19 Nov 2026)

opencode.ai/inference/go/v1/models · opencode.ai/docs/go (privacy table) · models.dev/api.json
`opencode-go` · opencode.ai/docs/agents · opencode.ai/docs/providers. Recorded in
`skill/opencode-evidence.json` → `iteration_38`.

## 24. Iteration-39 — which AA-Omniscience version each comparison reads (19 November 2026)

No new fact: a clarity round. Each router comparison now names one version. Step 4-OC orders the
pair on the frozen **v1** rows (MiMo-V2.6-Pro 8.4 vs GLM-5.3-Flash 7.5); the badge reads **v1.1**
against a budget `#1` (Sonnet 5.5 19 / 21 vs MiMo-V2.6-Pro −4.5 / 60.2%); with NC1 at `R = 3` the
rival is Argon, which has v1 rows only, so that comparison stays inside v1 (Sonnet 5.5 32 / 47%
vs Argon 42 / 15%) and the cell reads OpenCode †.

Recorded, not acted on: v1.1 would reverse the MiMo-V2.6-Pro / GLM-5.3-Flash order (−4.5 / 60.2%
vs 0.7 / 38.3%), which moves the `R = 3` research-synthesis pair; and Sonnet 5.5's v1.1 "19 / 21"
has no row in `opencode-evidence.json`. Both wait for the 1 Dec refresh. Recorded in
`skill/opencode-evidence.json` → `iteration_39`.

## 25. Iteration-40 — the `#2` slot, re-derived head-to-head (30 November 2026)

No new fact. The iteration-32 pair `Hy4 · MiMo-V2.6-Pro` for `agentic-code` / `terminal-tool` rested on a
mean taken over unequal anchor sets (MiMo-V2.6-Pro 0.63 over three rows, GLM-5.3-Flash 0.49 over six,
counting the saturated Terminal-Bench 2.1 and single-model rows). The method now: saturated anchors
(Terminal-Bench 2.1, SWE-bench Verified) are not read; an anchor that rates one eligible model gives it no
percentile; overlapping published intervals tie; and a `#2` is picked by comparing candidate pairs **only on the
anchors that rate both** (Rule BD1: two agreeing measurements, none opposed; a lone score row gives no
direction), then the more cap-efficient candidate wins a tie (`tasks/mo`).

### 25.1 Candidates × anchors (`agentic-code` / `terminal-tool`)

| anchor | Hy4 | MiMo-V2.6-Pro | DeepSeek V4.1 Flash | GLM-5.3-Flash |
|---|---|---|---|---|
| AA Terminal-Bench 4.0 (no interval) | 37.4 | 34.8 | 33.8 | 32.8 |
| Terminal-Bench 4.0, Vals (no interval) | 39.39 | 31.31 | 31.82 | 37.37 |
| Arena Agent, 13 Nov (± published) | 5.67 ±1.25 | 1.50 ±0.91 | 1.13 ±0.51 | 3.70 ±0.73 |
| DeepSWE v1.1 (± published) | n/p | n/p | n/p (previous revision only) | 64.3 ±6.5 |
| FrontierSWE v2 | n/p | n/p | n/p | 18.1 |
| Terminal-Bench 2.1, Vals — saturated, not read | n/p | n/p | n/p | 62.9 |
| tasks/mo (cap ÷ Arena p50) | 109 | 94 | 714 | 429 |

### 25.2 Pairs on the anchors that rate both

| pair | AA TB 4.0 | Vals TB 4.0 | Arena (intervals) | BD1 direction |
|---|---|---|---|---|
| Hy4 vs MiMo-V2.6-Pro | Hy4 | Hy4 | Hy4 (disjoint) | **Hy4** |
| Hy4 vs DeepSeek V4.1 Flash | Hy4 | Hy4 | Hy4 (disjoint) | **Hy4** |
| Hy4 vs GLM-5.3-Flash | Hy4 | Hy4 | tie (overlap) | **Hy4** (two agree, none opposed) |
| MiMo-V2.6-Pro vs DeepSeek | MiMo | DeepSeek | tie (overlap) | none — tied |
| MiMo-V2.6-Pro vs GLM-5.3-Flash | MiMo | GLM-Flash | GLM-Flash (disjoint) | none — tied |
| DeepSeek vs GLM-5.3-Flash | DeepSeek | GLM-Flash | GLM-Flash (disjoint) | none — tied |

Hy4 stays `#1`. The other three are tied, so the cap-efficient DeepSeek V4.1 Flash (714) takes `#2` ahead of
GLM-5.3-Flash (429) and MiMo-V2.6-Pro (94); MiMo-V2.6-Flash is beaten by all three. Effort follows E7:
DeepSeek `max` at `D ≥ 2`, Hy4 `high`. Pair `Hy4 · DeepSeek V4.1 Flash`, both columns.

### 25.3 The other rows MiMo-V2.6-Pro appears in

| row | result |
|---|---|
| `deep-reasoning` `#1` | holds: AA-HLE 49.4 vs 43.3 / 39.9 and CritPt 26.6 vs 24.0 / 15.4 — two distinct benchmarks, one direction, none opposed (BD1) |
| `science` `#1` | holds on SciCode + CritPt; SciCode is under review at AA — without it one measurement remains and the pair ties (open, not applied) |
| `knowledge-work` `#2` | holds: it beats GLM-5.3-Flash and MiMo-V2.6-Flash on both Elo rows |
| `doc-data-understanding`, `long-context`, `research-synthesis`, `workflow-automation` | not evaluable (fewer than two candidates besides the leader with two rows) — pairs unchanged |
| anything else | a default (no anchor): unchanged |

### 25.4 Consensus before → after the script fix

| tag | before: ranking (consensus, n) | band | after: ranking | band |
|---|---|---|---|---|
| agentic-code | Hy4 1.00/3 > MiMo-V2.6-Pro 0.63/3 > DeepSeek V4.1 Flash 0.53/3 > GLM-5.3-Flash 0.49/6 > MiMo-V2.6-Flash 0.12/3 | Hy4 | Hy4 0.97/3 > GLM-5.3-Flash 0.64/4 > DeepSeek V4.1 Flash 0.53/3 > MiMo-V2.6-Pro 0.52/3 > MiMo-V2.6-Flash 0.23/3 | Hy4 |
| deep-reasoning | MiMo-V2.6-Pro 1.00/2 > DeepSeek V4.1 Flash 0.60/2 > GLM-5.3-Flash 0.30/2 > MiMo-V2.6-Flash 0.00/2 | MiMo-V2.6-Pro | MiMo-V2.6-Pro 1.00/2 > DeepSeek V4.1 Flash 0.60/2 > GLM-5.3-Flash 0.30/2 > MiMo-V2.6-Flash 0.00/2 | MiMo-V2.6-Pro |
| knowledge-work | DeepSeek V4.1 Flash 0.92/2 > MiMo-V2.6-Pro 0.73/2 > GLM-5.3-Flash 0.37/2 > MiMo-V2.6-Flash 0.35/2 > Hy4 0.17/1 | DeepSeek V4.1 Flash | DeepSeek V4.1 Flash 0.92/2 > MiMo-V2.6-Pro 0.73/2 > GLM-5.3-Flash 0.37/2 > MiMo-V2.6-Flash 0.35/2 > Hy4 0.17/1 | DeepSeek V4.1 Flash |
| workflow-automation | DeepSeek V4.1 Flash 1.00/1 > Hy4 0.83/1 > MiMo-V2.6-Flash 0.67/1 > GLM-5.3-Flash 0.62/4 > MiMo-V2.6-Pro 0.33/1 | GLM-5.3-Flash | DeepSeek V4.1 Flash 1.00/1 > Hy4 0.83/1 > MiMo-V2.6-Flash 0.67/1 > GLM-5.3-Flash 0.50/3 > MiMo-V2.6-Pro 0.33/1 | GLM-5.3-Flash |
| long-context | MiMo-V2.6-Pro 0.67/2 > GLM-5.3-Flash 0.60/2 > DeepSeek V4.1 Flash 0.40/1 > MiMo-V2.6-Flash 0.00/1 | MiMo-V2.6-Pro, GLM-5.3-Flash | MiMo-V2.6-Pro 0.67/2 > GLM-5.3-Flash 0.60/2 > DeepSeek V4.1 Flash 0.40/1 > MiMo-V2.6-Flash 0.00/1 | MiMo-V2.6-Pro, GLM-5.3-Flash |
| research-synthesis | MiMo-V2.6-Pro 0.71/2 > GLM-5.3-Flash 0.50/1 > MiMo-V2.6-Flash 0.17/2 | MiMo-V2.6-Pro | MiMo-V2.6-Pro 0.71/2 > GLM-5.3-Flash 0.50/1 > MiMo-V2.6-Flash 0.17/2 | MiMo-V2.6-Pro |
| science | MiMo-V2.6-Pro 1.00/2 > DeepSeek V4.1 Flash 0.60/2 > GLM-5.3-Flash 0.20/2 > MiMo-V2.6-Flash 0.00/2 | MiMo-V2.6-Pro | MiMo-V2.6-Pro 1.00/2 > DeepSeek V4.1 Flash 0.60/2 > GLM-5.3-Flash 0.20/2 > MiMo-V2.6-Flash 0.00/2 | MiMo-V2.6-Pro |
| doc-data-understanding | DeepSeek V4.1 Flash 0.60/2 > Hy4 0.60/1 > MiMo-V2.6-Pro 0.40/1 > GLM-5.3-Flash 0.00/1 > MiMo-V2.6-Flash 0.00/1 | DeepSeek V4.1 Flash | DeepSeek V4.1 Flash 0.60/2 > Hy4 0.60/1 > MiMo-V2.6-Pro 0.40/1 > GLM-5.3-Flash 0.00/1 > MiMo-V2.6-Flash 0.00/1 | DeepSeek V4.1 Flash |

(“before” is the iteration-39 script; the `[NC1]` models are left out of the lists. Hy4 stays the `agentic-code` leader;
GLM-5.3-Flash overtakes MiMo-V2.6-Pro and DeepSeek in the mean once single-model anchors and TB 2.1 leave, which is why
`#2` is decided head-to-head and not by the mean.) Recorded in `skill/opencode-evidence.json` → `iteration_40`.


## 26. Iteration-41 — the 1 December 2026 refresh (read 2026-12-01)

Facts only; no rule logic touched. Every item below was read live on 1 Dec 2026 (UTC 05:09 at start). Pages that
need a login (`opencode.ai/console/go#limits`, `#privacy`) were **not** read — see 26.9.

### 26.1 What changed on Go

| fact | before (read 17–19 Nov) | now (1 Dec) | source |
|---|---|---|---|
| DeepSeek region | not recorded | docs/go: "DeepSeek V4.1 Flash and V4 Pro: select Global under Regions"; default allowed regions are Europe & United States (workspaces without saved privacy settings also allow Global for requests from China). LongCat 2.5 is hosted in China and "requires Global". Recorded in the README, **not** added to Step 7 rule 10 (a one-time workspace setting, the line fires on most `D ≤ 1` outputs) | opencode.ai/docs/go |
| Gemini 4 Argon, 50% discount | "applies through November 30, 2026" | **ended**. Go catalogue (`/inference/go/v1/models`): USD 4 / 20 / 0.20 per 1M, no multiplier, `go.monthly_usage` **30 / 120 / 35**; Zen catalogue (`/inference/v1/models`): same list price with a x0.5 multiplier `when date < 2026-12-01` (expired); models.dev comment: "full list prices … no multiplier on Go, notwithstanding the Go docs' introductory Argon discount through 2026-11-30" | catalogue + models.dev TOML |
| Gemini 4 Argon, Go limit after the offer | "not stated" | **USD 30 (Go) / 120 (Go Plus)** unchanged; est. 566 / 2,260 requests per 5 h unchanged | opencode.ai/go, catalogue |
| GLM-5.3 monthly limit | USD 100 (Go) / 200 (Go Plus), then 500 / 1,000 in the 19–22 Nov window | **USD 200 (Go) / 400 (Go Plus), Teams 205**; est. 2,640 / 5,280 per 5 h. No expiry sentence on docs/go | opencode.ai/go + catalogue (console `#limits` not read) |
| Go Teams | not recorded | USD 20 per member per month, two-member minimum; each member's limit is USD 5 higher than Go on every model | opencode.ai/docs/go |
| Go catalogue | 29 models | **35 ids** (incl. decision/embedding models); `glm-5.2` is **absent** | `/inference/go/v1/models` |

Zen's pricing table still prints "Gemini 4 Argon (50% off) USD 2 / 10" — a static label. The catalogue's multiplier has
expired and the Arena model page also still shows "USD 2 / 10 per 1M": three sources say list price (Go catalogue, Zen
catalogue after 2026-12-01, models.dev), two static labels say half. Resolved: **list price from 1 Dec**.

### 26.2 Catalogue and model list (opencode.ai/go, the 1 Dec limits table)

Est. requests per 5 h (Go / Go Plus) and monthly limit (Go / Go Plus), as printed: Kimi K3 98 / 392, USD 15 / 60 ·
Kimi K3.1 Pro 147 / 588, 15 / 60 · Qwen3.8 Max 162 / 647, 15 / 60 · Grok 4.7 169 / 676, 15 / 60 · **Step 5 (New)** 426 / 1,700,
15 / 60 · Qwen4 Max (New) 463 / 1,850, 15 / 60 · Gemini 4 Argon 566 / 2,260, 30 / 120 · GLM-5.2 792 / 2,370, 60 / 180 ·
DeepSeek V4 Pro 1,040 / 4,180, 15 / 60 · Hy4 preview 1,350 / 5,410, 30 / 120 · GPT-5.6 Luna 2,050 / 8,200, 15 / 60 ·
**GLM-5.3 2,640 / 5,280, 200 / 400** · Hy4 (New) 2,710 / 10,800, 60 / 240 · MiniMax-M3 3,210 / 9,620, 60 / 180 ·
MiMo-V2.6-Pro 3,260 / 13,000, 15 / 60 · Claude Haiku 5.5 3,850 / 15,400, 15 / 60 · MiniMax M3.1 Flash 3,880 / 15,500,
20 / 80 · GPT-6 Luna 4,230 / 16,900, 15 / 60 · Hy3 4,300 / 17,200, 60 / 240 · Qwen3.7 Plus 4,310 / 12,900, 60 / 180 ·
Qwen3.8 Flash 5,400 / 16,200, 30 / 90 · GLM-5.3-Flash 6,320 / 18,900, 60 / 180 · LongCat 2.5 (New) 11,400 / 45,700, 60 / 240 ·
MiMo-V2.6-Flash 30,100 / 60,200, 60 / 120 · DeepSeek V4.1 Flash 1017 43,300 / 86,700, 100 / 200 · Muse Spark 1.2 and 1.3
Contributor 45,300 / 90,600, 60 / 120 · **Hy4 flash (New, paid)** 60,700 / 121,000, 100 / 200 · Beam Free and Iceman
Contributor Free (limited time, unlimited).

- **GLM-5.2**: the docs page still lists it (USD 60 / 180, 792 est. requests) while the live Go catalogue (35 ids) does not,
  and models.dev marks `glm-5.2` `status = "deprecated"` on both providers; the Zen deprecation table dates it 19 Nov (summary
  read, not verbatim). Resolved by the live catalogue: **gone**; it was already "never selected".
- **Hy4 flash (paid)**: catalogue `hy4-flash`, released 2026-11-30, input 0.07 / output 0.281 per 1M, `go.monthly_usage` 100 / 200 / 105,
  no training. **No AA row and no Arena row** (AA's leaderboard has no such name; Arena lists Hy4, Hy4 preview only). Unrated, never selected.
- **Step 5 (paid)**: catalogue `step-5`, released 2026-11-30, 1M context, input 1.0 / output 2.7 per 1M, 15 / 60 / 20. AA has a row
  (changelog 30 Nov: **Intelligence Index 40**, USD 2.53 per task on the leaderboard); Arena lists only **"Step 5 Preview"** (Index 1,043,
  P50 USD 0.50), a different listing whose prices Go says match. One AA row and a preview-named Arena row are no independent
  pair of anchors: unrated, never selected (the rule for a new paid model without its own rows).
- Hy4 preview USD 30, Hy3 USD 60, LongCat 2.5 USD 60, MiniMax M3 USD 60, Muse Spark 1.2 USD 60, GPT-5.6 Luna USD 15,
  DeepSeek V4 Pro USD 15, Beam Free, Iceman Contributor Free: all already on the never-selected / dominated lists; nothing to change.
- Privacy table re-read (docs/go): Muse Spark Contributor and Iceman Contributor Free train on prompts; all other paid models are not trained on — **no row changed**.

### 26.3 Zen (docs/zen and `/inference/v1/models`)

Free list (12, as printed): DeepSeek V4.1 Flash Free · MiMo-V2.6-Flash Free · Nemotron 3.5 Lightning · Nemotron 3.5 Super VL ·
Big Pickle · **Tidepool Alpha Free** · **Seaglass Alpha Free** · **Iceman Free** · Beam Free · Flint 40B Free · Hy4 flash Free ·
Jev 1.13 Free. `deepseek-v4.1-flash-free` is live (200k context / 32k output, cost 0) — the FR1 twin stands, FR1's text is unchanged.
Gemini 3.8 / 3.7 / 3.6 Flash: "50% discount applies through December 31, 2026" (a summary read, not verbatim; no router rule uses it; E10 is
unaffected). The three new Zen names went into the never-selected lists; "Inkling 2 Small Free" and "Nemotron 3 Ultra" are no longer on the
free list and left them.

### 26.4 Console changelog

`opencode.ai/console/changelog` newest entries are 14 Nov (WeChat Pay for Go), 12 Nov (signed token to custom gateways), 10 Nov
(Controls sections; Claude/ChatGPT subscription usage counted at USD 0). **Nothing since 17 Nov**; none touches models, limits,
prices, privacy or discounts.

### 26.5 Agent Arena — a new snapshot, and a new metric

The page is headed **Nov 22, 2026** (69 models, 3,175,883 sessions) and now ranks by an **Agent Arena Index** (Elo-like; the Argon
page shows ± 12), not by the "net improvement %" of the 13 Nov snapshot. Consequences:
- **Cost column refreshed whole** from the 22 Nov "Cost per task (P50)" column (`tasks/mo = cap ÷ p50`, 17 rows): MiMo-V2.6-Pro 0.19 → 79 ·
  GLM-5.3 1.29 → **155** (cap 200) · Kimi K3 1.60 → 9 · Grok 4.7 3.44 → 4 · Muse Spark 1.3 0.58 → 103 · GLM-5.3-Flash 0.22 → 273 ·
  MiMo-V2.6-Flash 0.08 → 750 · DeepSeek V4.1 Flash 0.17 → 588 · GPT 6 Luna 0.11 → 136 · Qwen3.8 Max 1.45 → 10 · MiniMax M3 0.80 → 75 ·
  Qwen3.7 Plus 0.17 → 353 · Claude Haiku 5.5 (High) 0.15 → 100 · Gemini 4 Argon 1.35 → **22** · Qwen4 Max (xHigh, Preliminary) 0.51 → 29 ·
  Hy4 (Preliminary) 0.40 → 150 · **Kimi K3.1 Pro: cost N/A on the page → n/p** (was 13).
- Argon: 1.35 is 1.99× the 13 Nov 0.68, which is exactly the router's own "≈ 20 at list prices" derivation (2 × 0.68); read as a list-price
  cost → 22 tasks/mo. (The Arena model page still prints "USD 2 / 10 per 1M" as its token price, so if 1.35 were still a half-price cost the list-price
  figure would be about 11; flagged, the router uses 22.)
- **Scores are not mixed**: the 13 Nov net-improvement scores and ± stay in the anchor dated; Notes keep "at USD x (13 Nov)" dated figures. Index values read on 22 Nov, recorded
  in `opencode-evidence.json` → `iteration_41.arena_index_2026_11_22`, **not used by any rule**: Hy4 1,176 (Prelim.) · MiMo-V2.6-Pro 1,112 · DeepSeek V4.1 Flash 1,108 ·
  GLM-5.3 1,098 · GLM-5.3-Flash 1,047 · MiMo-V2.6-Flash 1,090 · Argon 1,229 · Haiku 5.5 High 1,097 · Qwen4 Max 1,190 (Prelim.) · Kimi K3.1 Pro 1,146 · Kimi K3 1,094 ·
  Grok 4.7 1,112 · GPT 6 Luna Max 1,100 · Muse Spark 1.3 1,113 · Qwen3.8 Max 1,089 · Qwen3.7 Plus 985 · MiniMax M3 966.
- Re-deriving the `#2` slot with the Index instead of the 13 Nov scores (± read only for Argon, so an interval overlap is assumed for gaps below 25): Hy4 still beats all three,
  MiMo-V2.6-Pro and DeepSeek V4.1 Flash tie (4 points), GLM-5.3-Flash falls below both — GLM-5.3-Flash vs the other two stays opposed (Vals TB 4.0 for it, AA TB 4.0 and the Index against) so no BD1 direction
  appears and the cap-efficient DeepSeek keeps `#2` (588 vs 273 vs 79). `derive_opencode_rows.py` on the refreshed cost column prints the same pairs as before.
  **Open item for the next refresh**: re-base the Arena anchor on the Index (needs ± for each model page) and re-read the `D ≤ 1` Flash-tier sentence
  ("MiMo-V2.6-Flash trails"), which the Index no longer supports (MiMo-V2.6-Flash 1,090 > GLM-5.3-Flash 1,047). The sentence is dated 13 Nov and stays.

### 26.6 AA Intelligence Index

AA's methodology page now reads **v5.0.2** (24 Nov: Terminal-Bench 4.1 — same 66 tasks, updated verifiers — and a newer FrontierCode 2.0 trajectory scanner);
9 evaluations in four 25% groups: AA-Briefcase v1.1, AutomationBench-AA, GDP.pdf · FrontierCode-AA 2.0, Terminal-Bench 4.1 · Terminal-Bench-Science 0.1, CritPt v2 Hard Subset ·
AA-Omniscience v1.1, HLE-Diamond. Leaderboard values read 1 Dec (Index, USD per task): Hy4 35 (1.03) · MiMo-V2.6-Pro 30 (0.26) · MiMo-V2.6-Flash 27 (0.13) ·
DeepSeek V4.1 Flash 1017 Max **32** (0.60; v5.0.1 table: 33) · GLM-5.3 Max 32 (5.01) · GLM-5.3-Flash Max 28 (0.58) · Argon High **51** (7.06; v5.0.1: 50, 9.95) ·
Claude Haiku 5.5 Max **37** (0.41; v5.0.1: 36) · Qwen4 Max 43 (3.27) · Kimi K3.1 Pro **47** (3.68; v5.0.1: 46) · Step 5 40 (2.53) · MiniMax M3.1 Flash 29 (0.49) · Claude Fable 5.2 Max 65.
**The router's `II v5` column stays on v5.0.1** (one version per comparison; Sonnet/Opus/Fable and the badge cells would have to move in the same pass) — the pass is the open item.
SciCode "under review": **not found** on the pages read (the methodology page's SciCode section was in the unread part); the `science` row stays as iteration-40 left it, dependent on it.
HLE-Diamond (10%), CritPt v2 Hard Subset (10%) and AA-Omniscience v1.1 (15%) are in v5.0.2 as the router assumes.

### 26.7 Decision item (not applied): GLM-5.3 and BUD1

| model | cap (Go) | Arena p50 | tasks/mo | AA USD/task | cap share per AA task | Arena Index (22 Nov) |
|---|---|---|---|---|---|---|
| GLM-5.3 | 200 | 1.29 | 155 | 5.01 | 2.5% | 1,098 |
| Hy4 | 60 | 0.40 | 150 | 1.03 | 1.7% | 1,176 |
| MiMo-V2.6-Pro | 15 | 0.19 | 79 | 0.26 | 1.7% | 1,112 |
| DeepSeek V4.1 Flash | 100 | 0.17 | 588 | 0.60 | 0.6% | 1,108 |
| GLM-5.3-Flash | 60 | 0.22 | 273 | 0.58 | 1.0% | 1,047 |

BUD1 names GLM-5.3 premium. By its own `tasks/mo` yardstick GLM-5.3 (155) now buys as many tasks as the budget leader Hy4 (150) and more than MiMo-V2.6-Pro (79).
Recommendation (the rule text is **unchanged**): keep it premium by name — (1) the limit changed three times between 10 Nov and 1 Dec (15 → 100 → a 500 / 1,000 window to 22 Nov → 200) and has no stated end;
(2) it does not lead on quality either (AA 32 vs Hy4 35; Arena Index 1,098 vs 1,176), its edge is the escalation role (Terminal-Bench / FrontierSWE v2); (3) at USD 5 per AA task a default pair slot costs
more per answer than the budget tier whatever the cap. Revisit when the limit has held for two reads and the user wants GLM-5.3 as a default `#2`.

### 26.8 Records
Sources, read 2026-12-01: opencode.ai/docs/go, opencode.ai/go, opencode.ai/docs/zen, opencode.ai/console/changelog, opencode.ai/inference/go/v1/models (complete),
opencode.ai/inference/v1/models (first 40k of 138k characters read verbatim), models.dev `providers/opencode*/models/*.toml` (raw GitHub), arena.ai/leaderboard/agent (full 69-row table, browser),
arena.ai/leaderboard/agent/models/gemini-4-argon-high-fpb3, artificialanalysis.ai/leaderboards/models, /changelog, /methodology/intelligence-benchmarking (first 40k of 206k read).
Recorded in `skill/opencode-evidence.json` → `iteration_41`.

### 26.9 Not read — the user should verify
`opencode.ai/console/go#limits` (GLM-5.3 USD 200 / 400 and every limit: login), `#privacy` per model (login), the Zen deprecation table and privacy section verbatim (page text was cut at
40k characters; the summary says GLM 5.2 and 5.1 on 19 Nov, LongCat-2.0 on 22 Nov), AA changelog entries of 14–15 Nov, the AA methodology SciCode / CritPt v2 / Version-history sections, the rest of the Zen `/v1/models` list (about 100k characters).

### 26.10 Claude side (read 2026-12-01)

- **Opus 4.8 fast mode**: deprecated 30 Oct, **removed 30 Nov 2026** (release notes: `speed: "fast"` on `claude-opus-4-8` now errors; the model stays Active, not sooner than 28 May 2027).
  Fast mode is on **Fable 5.2** (launched 9 Nov), **Opus 5.5** and Mythos 5.2 (Opus 5 research preview): "up to 2.5x higher output tokens per second at premium pricing". The speed line now
  fires for Opus 5.5 / Fable 5.2 only and, per the iteration-40 principle, carries no price: the Claude Code fast-mode page says subscription plans get it "via usage credits only and not
  included in the subscription rate limits", so the line says so in quota words (the API prices are exactly 2x standard: Fable 5.2 16/80 vs 8/40, Opus 5.5 8/40 vs 4/20 — recorded, not routed on).
- **Model table** (platform.claude.com/docs/en/about-claude/models/overview, model-deprecations): Fable 5.2, Fable 5.1, Fable 5, Opus 5.5, Opus 5, Opus 4.8, Sonnet 5.5, Sonnet 5, Haiku 5.5 **Active**;
  Opus 4.5 **deprecated** 23 Nov (retires 22 Jan 2027); Sonnet 4.5 **retired** 30 Nov; Haiku 4.5 Active with "not sooner than October 15, 2026" (a past floor the page does not reconcile — the router's
  Haiku 4.5 row says exactly that and stays). The table has no "Legacy" status: the router's "Legacy" is its own role label (never selected / gate only), not a platform status; no row contradicts the platform.
- **Claude Code 2.1.333** (30 Nov). Aliases (`/model opus|sonnet|haiku|fable`): Opus 5.5 v2.1.280+, Sonnet 5.5 v2.1.284+, Haiku 5.5 v2.1.293+, Fable 5.2 v2.1.321+ — Step 7 rule 8 unchanged.
  Default effort in Claude Code, verbatim: "Fable 5.2, Opus 5.5, Sonnet 5.5, and Haiku 5.5 default to medium" — the roster's "medium" holds (the API overview page: Fable 5.2 high, Opus 5.5 medium, Sonnet 5.5 high, Haiku 5.5 medium).
  `ultrathink` raises that turn to `xhigh` (terminal v2.1.311+, VS Code and the desktop Code tab v2.1.316+); the page states no model restriction and Fable models support `xhigh`, so Step 7 rule 5 stands.
  Not found on the pages read: the words `ultracode` and "5-hour" (the windows wording stays as is).

### 26.11 End map — what is date-bound, and when to look again

| sentence in the router | ends | next check |
|---|---|---|
| Zen "Gemini 3.8 / 3.7 / 3.6 Flash 50% off" (not in the router) | 31 Dec 2026 | 1 Jan 2027, only to keep the record |
| Argon's 50% discount | ended 30 Nov 2026 | done — list prices; recheck Arena p50 (if 1.35 turns out half-price, 22 → about 11) |
| GLM-5.3 limit USD 200 (no stated end) | none stated | every refresh: it changed three times in three weeks |
| "limited time" free models (Beam Free, Iceman Contributor Free, Zen free list) | none stated | every refresh |
| Arena "22 Nov" snapshot (cost p50; score now an index) | the page updates live | next refresh; re-base the score anchor on the Index (± per model page) |
| AA `II v5` column at v5.0.1 (read 10–17 Nov); AA now v5.0.2 | — | next refresh: re-base the whole v5 column and the badge cells in one pass (needs Claude rows too); SciCode status |
| Haiku 4.5 "not sooner than 15 Oct 2026" (floor passed) | — | next refresh: any retirement date |
| Opus 4.5 deprecated, retires 22 Jan 2027; Opus 4.8 not sooner than 28 May 2027 | 22 Jan 2027 | before 22 Jan 2027 (roster does not list Opus 4.5) |
| Claude roster (1 Dec 2026), Go catalogue (1 Dec 2026) | — | next refresh |


## 27. Iteration-43 — same-version evidence, 22 Nov Arena Indices (read 2026-12-01)

Extends §26 (iteration-41). Method: AA model / evaluation pages read with a plain HTTP GET
(embedded model data, no browser); Arena model pages return 403 to a plain GET — **Arena needs a
browser**, so its 22 Nov 2026 Indices are recorded here only, never entered into
`opencode-evidence.json`, and carry no published interval that could set a direction. `date`:
1 Aralık 2026 Salı 12:13:00. Manager validation: `manager-evidence.md`; worker collection:
`evidence-complete.md` and `sources3/*.csv` (işçi toplaması).

### 27.1 Agent Arena, 22 Nov 2026 (Index / median USD per task, no interval published)

| model | Index | USD/task |
|---|---|---|
| Claude Fable 5.2 Max | 1,449 | 20.47 |
| Claude Opus 5.5 Max | 1,342 | 7.12 |
| Claude Sonnet 5.5 Max | 1,292 | 6.00 |
| Claude Opus 5.5 High | 1,275 | 2.44 |
| Gemini 4 Argon High | 1,229 | 1.35 |
| Claude Sonnet 5.5 High | 1,202 | 0.96 |
| Qwen4-Max xHigh (Preliminary) | 1,190 | 0.55 |
| Hy4 (Preliminary) | 1,176 | 0.40 |
| Kimi K3.1 Pro Max | 1,146 | n/a |
| MiMo-V2.6-Pro | 1,112 | 0.19 |
| DeepSeek V4.1 Flash 1017 Max | 1,108 | 0.17 |
| Grok 4.7 xHigh | 1,112 | 3.44 |
| GLM-5.3 Max | 1,098 | 1.30 |
| Claude Haiku 5.5 High | 1,097 | 0.16 |
| Hy4 preview | 1,094 | 0.44 |
| MiMo-V2.6-Flash | 1,090 | 0.08 |
| GLM-5.3-Flash | 1,047 | 0.22 |

No ± was read for these Index rows, so no tie or BD1 direction is claimed from Arena.

### 27.2 Same-version AA v5.0.2 rows (separate labels; v1 rows stay separate)

Index v5.0.2 / TB 4.0 / TB 4.1 / HLE-Diamond / CritPt v2 Hard / FrontierCode-AA 2.0 /
TB-Science 0.1 / Omniscience v1.1 index — see `opencode-evidence.json` → `iteration_43` and the
new anchors. TB 4.1 is the same 66 tasks with updated verifiers; it is **never** a second
measurement of a TB 4.0 row, and the derive consensus does not read it. Vals Terminal-Bench 4.0
(Updated 11/19/2026) carries no rung label, so it stays n/p for the badge.

### 27.3 Worker collection (işçi toplaması)

AA-LCR v1.1: MiMo-V2.6-Pro 86.33, GLM-5.3-Flash 80.00, DeepSeek 82.67, Hy4 74.33.
GLM-5.3-Flash GDP.pdf 15.4. DeepSWE v1.1 official page 403; mirror "27 Nov capture"
(57 configurations). FrontierSWE v2 GLM-5.3 Flash 18.1 (frontierswe.com). AA-Omniscience
v1.1 accuracy / hallucination: Sonnet high 50.3% / 63.6%, Sonnet xhigh 50.9% / 61.7%,
Opus xhigh 65.5% / 65.0%, Argon high 48.3% / 4.3%, MiMo-Pro 34.8% / 60.2%,
GLM-5.3-Flash max 28.2% / 38.3%, DeepSeek max 39.6% / 64.1%, Hy4 50.0% / 89.1%.

## 28. Iteration-45 — the 8 December 2026 Go console (read 2026-12-08)

Source of the Go facts: the user's PDF of `opencode.ai/console/go` (captured 8 Dec 2026 08:24, 30 models, LIMITS tab only; the
Kimi K3.1 Pro Go Plus cell was read from text extraction). No Go console, Arena or Zen page was read from the web. AA, models.dev
and Zen's `/v1/models` were read by plain GET on 8 Dec 2026 (details in `opencode-evidence.json` → `iteration_45`).

### 28.1 What changed on the page (Go / Go Plus: est. requests per 5 h, monthly limit)

- **New:** GLM-5.4 198 / USD 15 (Go Plus 792 / USD 60) · MiniMax M4 790 / USD 15 (3,160 / USD 60) · SubQ Savant 1.4 Free (limits not seen).
- **Step 5 (paid):** USD 15 → **USD 60** (1,700 per 5 h; Go Plus 5,110 / USD 180), the banner says higher limits for a limited time.
  Still never selected (one AA row, a preview-named Arena row: unrated).
- **Not on the page any more:** GLM-5.2 and Kimi K2.7 Code (already gone), Hy3, Hy4 Preview, LongCat-2.0, Beam Free (already never selected).
  Beam Contributor is tagged New / Limited regions / Limited time (unlimited, trains on prompts: still never selected).
- Every other cap equals the pool table; Kimi K3.1 Pro (588 per 5 h at USD 60) equals the router's cap 60.

### 28.2 GLM-5.4 and MiniMax M4 (AA v5.0.2, Max, read 8 Dec 2026)

| | GLM-5.4 | MiniMax M4 |
|---|---|---|
| Go id / released / context | `glm-5.4` / 2026-12-03 / 1M, output 131k | `minimax-m4` / 2026-12-03 / 1M, output 262k |
| Go variants (models.dev) | `low` · `high` · `max` (AA default `max`) | `low` … `max` (AA lists Max only; default n/p) |
| Inputs | text, image, pdf | text, image |
| II v5 (USD/task) | 41.7 (5.08); High 35.9 (3.30); Low 31.0 (2.71) | 46.7 (1.74) |
| TB 4.1 (not 4.0) | 46.5 | 56.1 |
| FrontierCode-AA 2.0 | 28.2 | 32.9 |
| HLE-Diamond / CritPt v2 / TB-Science | 36.9 / 52.0 / 24.8 | 43.7 / 49.0 / 43.3 |
| Omniscience v1.1 index / accuracy / hallucination | 17.2 / 26.0 / 11.9 | 16.4 / 41.0 / 41.6 |
| AutomationBench / GDP.pdf / MMMU-Pro | 69.4 / 21.6 / 79.4 | 70.6 / 27.4 / 81.4 |
| AA-Briefcase Elo (95%) | 1653 (1641–1666) | 1629 (1618–1641) |
| Not published | TB 4.0, GDPval-AA, AA-LCR, Arena, Vals, DeepSWE, FrontierSWE; training flag n/p (models.dev has no field) | same |

Both are **rated** (the AA rows are for the served model and rung) and, with no Arena `tasks_mo`, tier **P** under Rule VR1: never `#1` or `#2`;
A1-OC does not name them. The derive script's pairs are unchanged (byte-identical `--json` output before and after the evidence rows).
Share proxy from the console (second proxy, not used by VR1; requests per task over the rated models run 54–368, mostly 80–210):
GLM-5.4 ≈ 5–12 tasks a month (share 8–20%); MiniMax M4 ≈ 19–49 (share 2.0–5.3%) — M4 is at or above the 2% ceiling at every proxy,
the Arena row decides it. Cap per AA index task: GLM-5.4 34%, M4 12% (MiMo-V2.6-Pro 1.7%).

### 28.3 Free models (Zen live list, models.dev)

`mimo-v2.6-flash-free` and `deepseek-v4.1-flash-free` are still the two proven twins. `subq-savant-1.4-free` (canonical
`subquadratic/subq-savant-1.4`, 4M context, status beta, released 2026-12-04 on Zen) has **no paid twin** on Go or Zen and no AA row (AA lists
only the decision model SubQ Snap 1.3): unmeasured, never selected (Rule FR1). `tinsel-alpha-free` is on Zen's list and in none of the router's
lists: an unmeasured alpha free model, covered by FR1's "every other free model". No `glm-5.4-free` or `minimax-m4-free` exists.

### 28.4 Not verified

Training flags of GLM-5.4, MiniMax M4 and SubQ Savant 1.4 Free (treated as non-confidential-unknown); the Kimi K3.1 Pro Go Plus cell;
the end of Step 5's limited-time limits; Arena Agent rows (cost p50 → `tasks_mo`) for GLM-5.4 and MiniMax M4 need the browser.


## 29. Iteration-46 — the Step 4-OC evidence column, moved out of SKILL.md (8 December 2026)

The Step 4-OC table in `SKILL.md` keeps the pairs and a one-line pointer per row (the pairs are derived by Rule VR1,
`scripts/derive_opencode_rows.py`); the long evidence sentences each row used to carry are kept here verbatim, unchanged.

### 29.1 Evidence sentences, one per row

- **any tag, `D ≤ 1`** — Price and cap decide: on the 13 Nov Arena snapshot GLM-5.3-Flash (3.70 ±0.73 at USD 0.14, cap USD 60) and DeepSeek 1017 (1.13 ±0.51 at USD 0.14, cap USD 100) lead the Flash tier, MiMo-V2.6-Flash trails (0.64 ±1.01 at USD 0.08); research-synthesis drops DeepSeek and Hy4 (gate) → GLM-5.3-Flash · MiMo-V2.6-Flash
- **`agentic-code`** — VR1 on TB 4.0 / Vals TB 4.0 / DeepSWE / FrontierSWE / FrontierCode 2.0: DeepSeek E 2.10 (TB 33.8, Vals 31.8, FC 28.2) ties GLM-5.3-Flash 1.89 — left takes the lower share_eff; right breaks the GLM-5.3-Flash / GLM-5.3 tie (E 1.89 / 1.45) on higher perf → GLM-5.3 `#2`. Argon is `#1` at `D = 3` / `R = 3` (GM1): AA TB 4.0 57.1, Vals 57.6, FrontierSWE v2 55 (vs 37.4 / 18.1), still behind Claude (60–64)
- **`terminal-tool`** — The row's own Step 2 anchors only — TB 4.0 as two measurements of the same 4.0 version (AA 32.8 / Vals 37.4 for GLM-5.3-Flash `max`, 33.8 / 31.8 for DeepSeek): GLM-5.3-Flash perf 86.6 (E 2.16) ties DeepSeek 80.7 (E 2.02) — left takes the lower share_eff; right: GLM-5.3-Flash, then GLM-5.3 on the higher-perf tie-break (99.4). Argon `#1` at `D = 3` / `R = 3` (GM1): TB 4.0 57.1 (Sonnet 63.6, Opus 59.6)
- **`deep-reasoning`** — HLE-D 32.7 / 25.3 / 18.2, CritPt v2 39.0 / 25.0 / 24.5 (Hy4 / DeepSeek / GLM-Flash): VR1 left: DeepSeek E 1.77 over GLM-5.3-Flash 1.48, tied → lower share_eff; right: Hy4 (perf 100) on the tie with DeepSeek, DeepSeek `#2` clear (E 1.62 over GLM-5.3). Argon `#1` at `D = 3` / `R = 3` (GM1): HLE-Diamond 56.7, CritPt v2 52.5 (vs Hy4 32.7 / 39.0); ARC-AGI-2 91.3 (next best 61.3, the dominated V4 Pro); Opus 5.5 leads HLE/CritPt
- **`knowledge-work`** — DeepSeek 1017 leads both Elo rows with disjoint 95% intervals: GDPval-AA 1746 (1725–1767) vs MiMo-V2.6-Pro 1692 (1672–1712), Briefcase 1570 (1560–1580) vs 1512 (1503–1521); AnalystAgent has no 1017 row. VR1 ties DeepSeek (E 2.50) with MiMo-V2.6-Flash (E 1.77) and both tie-breaks agree, so the pair is the same both ways. These are `max`-rung figures and `max` is the rung written from `D ≥ 2` (E7); the badge is OpenCode † at `R ≤ 2` (Step 6)
- **`workflow-automation`** — GLM-5.3-Flash leads the multi-anchor band (ITBench 51.2, EnterpriseOps-Gym, AutomationBench 60.4); VR1: only GLM-5.3-Flash and GLM-5.3 clear the coverage rule (4 of 4 anchors each), E 2.35 vs 1.47 clear → GLM-5.3-Flash `#1`; `#2` DeepSeek (AutomationBench-AA 66.6, E 2.50) over MiMo-V2.6-Flash (64.0, E 2.40) on the tie. At `D = 3` / `R = 3` Argon is `#1` (GM1) — 77.5 (Sonnet 5.5 71.8)
- **`long-context`** — AA-LCR 86 (MiMo-V2.6-Pro) vs 80; MLCR-AA (previous version) 51 (GLM-5.3-Flash) vs 18: VR1 takes GLM-5.3-Flash `#1` (perf 96.3, E 2.41, clear over GLM-5.3 1.44); `#2` DeepSeek (LCR 82.7, E 2.40) over MiMo-V2.6-Flash (74.3, E 2.15) on the tie. DeepSeek 1017 has no same-version MLCR-AA row. Kimi K3 sits above the share ceiling (VR1)
- **`research-synthesis`** — Omniscience v1.1 only (versions never mix): GLM-5.3-Flash 0.7 index / 28.2% accuracy / 38.3% hallucination, MiMo-V2.6-Flash −10.8 / 27.2 / 52.2, GLM-5.3 6.0 / 32.3 / 38.9, MiMo-V2.6-Pro −4.5 / 34.8 / 60.2; VR1 ties GLM-5.3-Flash (E 2.26) with MiMo-V2.6-Flash (1.89) — lower share_eff left; right: GLM-5.3-Flash, then GLM-5.3 (higher perf). **DeepSeek and Hy4 are gated out** (factual recall). At `D = 3` / `R = 3` Argon is `#1` (GM1): v1.1 index 46.1, hallucination 4.3% (Sonnet 5.5 `high` 18.7 / 63.6%, `xhigh` 20.6 / 61.7%)
- **`science`** — HLE-D 32.7 / 25.3 / 18.2 / 15.2, CritPt v2 39.0 / 25.0 / 24.5 / 34.0, TB-Science 12.9 / 12.9 / 4.8 / 5.7 (Hy4 / DeepSeek / GLM-Flash / MiMo-Pro): VR1 left: DeepSeek E 2.01 over GLM-5.3-Flash 1.30, tied → lower share_eff; right: Hy4 (perf 100) on the tie, DeepSeek `#2` clear (E 1.82). Argon leads every v5.0.2 science anchor — HLE-Diamond 56.7, CritPt v2 52.5, TB-Science 52.9 vs Hy4 32.7 / 39.0 / 12.9 — so GM1 makes it `#1` in the right column (Hy4 → `#2`)
- **`doc-data-understanding`** — DeepSeek 1017 leads the consensus (MMMU-Pro 80.6, GDP.pdf 17.2); only DeepSeek is rated on both anchors, so the coverage rule makes it the only leader; `#2` MiMo-V2.6-Flash (MMMU-Pro 73.1, E 2.27) over GLM-5.3-Flash (GDP.pdf 15.4, E 1.78) on the tie. Both take images (Qwen3.8 Flash's MMMU-Pro row is n/p — a different model). Kimi K3.1 Pro sits above the share ceiling (VR1, n/p cost)

### 29.2 The two cuts that are not in this table

- Step 7 rule 11 (the Gemini line) used to add: "a request draws about 23× the shared allowance a MiMo-V2.6-Pro one does (Go's 5-hour estimates, 142 vs 3,260 — a proxy)." Rule GM1 still states it.
- Step 7 rule 8 used to add "(older builds: use `/model claude-haiku-5-5`)" after the Haiku alias.

### 29.3 Pool-table notes and the never-selected list, as they stood before iteration-46

- **15 Dec 2026 Go console check (`opencode.ai/console/go`, plain GET):** the row still reads `"DeepSeek V4.1 Flash 1017"` and limits are unchanged — USD 100 / 43,300 req per 5 h (Go Plus USD 200 / 86,700); all 30 console models and all other limits are identical to 8 and 10 Dec, while `models.dev/api.json` (`opencode-go`, `deepseek-v4.1-flash`) moved to `"DeepSeek V4.1 Flash 1214"` on 2026-12-14 (see §33).
- | 8 | **DeepSeek V4.1 Flash** | n/p | 34 | n/p | 32 (0.60) | 100 | 588 | B | **Go serves the 1017 build** (catalogue name "DeepSeek V4.1 Flash 1017"; models.dev: Go and Free moved to it on 2026-10-20). Every figure here is the **1017 revision** unless it says otherwise: AA v5 32 (USD 0.60; `high` 29 @ 0.46), TB 4.0 34, Vals TB 4.0 31.8, Arena Agent 1.13 ±0.51 at USD 0.14 (13 Nov), GDPval-AA 1746 (95% 1725–1767), Briefcase 1570 (1560–1580; `high` 1416), AutomationBench 67; **hallucination 64.1% on Omniscience v1.1 — kept out of factual recall**; 142 tok/s. No v4.3.2 row exists for 1017 (`n/p`). Peak hours 2×; cap USD 100 |
- | 17 | **Gemini 4 Argon** | **53** (High) | 57 | 1.99 | 51 (7.06) | 15 | 11 | **G** | **`opencode-go/gemini-4-argon`**: Go lists it as not trained on (docs/go, 1 Dec 2026). Cap USD 15 (Go Plus USD 60 / 566 per 5 h; console, 3 Dec 2026); Highest AutomationBench-AA (77.5); Omniscience v1.1 46.1, hallucination 4.3% (lowest rated); HLE-Diamond 56.7; Vals TB 4.0 57.6; `low`/`medium`/`high`. Rule GM1 only |
- | 20 | **Qwen4 Max** | n/p | 48 | n/p | 43 (3.27) | 15 | 29 | **P** | `qwen4-max`, on Go 16 Nov, not trained on, 1M, text+image+video; AA v5 43 (rung n/p; Arena xHigh) — TB 4.0 48.5 / Vals 48.48; Arena 7.46 ±1.34 at USD 1.46 (13 Nov, Preliminary). Dominates Qwen3.8 Max; `low`/`high`/`xhigh` → `xhigh` |
- | 21 | **Hy4** | n/p | 37 | n/p | 35 (1.03) | 60 | 150 | **B** | `hy4`, on Go 4 Nov, not trained on, 1M, text+image; `none`/`high` → `high`. AA v5 35 @ USD 1.03 at its only reasoning rung `high` (Step 5), TB 4.0 37.4 (AA) / 39.39 (Vals), FrontierCode-AA 2.0 31.2; Arena 5.67 ±1.25 at USD 0.55 (13 Nov, Preliminary) — leads the routable tier on all three coding anchors |
- | 22 | **GLM-5.4** | n/p | n/p | n/p | 42 (5.08) | 15 | n/p | **P** | `glm-5.4`, on Go 3 Dec, 1M, text+image; `low`/`high`/`max` → `max`. AA v5 42 at `max` (`high` 36 @ 3.30), TB 4.1 46.5; no Arena row, privacy n/p; 198 per 5 h ≈ 5–12 tasks/mo (share 8–20%). Never emitted |
- | 23 | **MiniMax M4** | n/p | n/p | n/p | 47 (1.74) | 15 | n/p | **P** | `minimax-m4`, on Go 3 Dec, 1M, text+image; `low` … `max`. AA v5 47 (`max` only), TB 4.1 56.1; no Arena row, privacy n/p; 790 per 5 h ≈ 19–49 tasks/mo (share 2.0–5.3%; the Arena row decides). Never emitted |
- Never selected: GPT 5.6 Luna, GLM-5.2, MiMo-V2.5 (+ Pro, Free), Muse Spark 1.2, MiniMax M3.1 Flash (paid, USD 20 cap), Hy4 Preview, LongCat-2.0, LongCat-2.5 (paid, USD 60 cap), Hy3, Step 5 (paid, USD 60 cap, limited time), Hy4 flash (paid, USD 100 cap), Beam Free, Beam Contributor (free, limited regions, trains on prompts), Iceman Contributor Free, LongCat 2.5 Free, Hy4 flash Free, SubQ Savant 1.4 Free, Big Pickle, Tidepool Alpha Free, Seaglass Alpha Free, Iceman Free, Flint 40B Free, Jev 1.13, Nemotron 3.5 Lightning / 3.5 Super VL Free (Grok 4.6, Kimi K2.6, MiniMax M2.7, MiMo-V2.5 / Pro, LL Alpha Free and Exo Free left Go).

### 29.4 Legend and row notes, as they stood before iteration-46 (second pass)

- `tasks/mo` = `cap ÷ Arena p50 cost per real agent task` (order of
magnitude: how many real tasks the month's allowance buys if spent on that model alone; ONE Arena snapshot for every row — the Agent Arena page headed 22 Nov 2026 (read 1 Dec), cost p50 only, the whole column refreshed together (Arena now scores on an index; the Notes' Arena scores stay the dated 13 Nov rows) — informational only; Rule VR1
sets the tier by that data: routable when the share is at or below 2%).
- Best index per dollar; leads SciCode in the routable tier (60.9) — Hy4 leads HLE-D / CritPt v2 / AA TB 4.0 (since 4 Nov); no independent coding row beyond AA / Arena; takes images; **no effort variant**
- Contested coder; best AA-LCR (88.7); MMMU-Pro 80.5 sits just under DeepSeek 1017's 80.6; weak prompt-injection resistance; `max` only; no AA v5 row — A1-OC uses Kimi K3.1 Pro instead
- Step 1 factual-recall row, longer form: a conservative gate that stays. Same-version evidence (AA-Omniscience v1.1, 11 Nov 2026, no interval published): the served 1017 revision hallucinates 64.1% at `max` (61.2% at `high`) against MiMo-V2.6-Pro 60.2% and GLM-5.3-Flash 38.3%, and Hy4 hallucinates 89.1% at `high` — the pool's worst (accuracy 50.0%, index 5.4) — high in absolute terms, a few points from the `#1`, far above the `#2` (the earlier revision's 96.5%, v1, is not this model) |


## 30. Iteration-46 — the Antigravity arm (Google AI Pro, read 2026-12-08)

Method: plain `Invoke-WebRequest` GETs of `artificialanalysis.ai/models/gemini-4-neon`, `-gemini-4-carbon`, `-gemini-4-hydrogen`,
`-claude-opus-5-5` and `-claude-sonnet-5-5` on 8 Dec 2026; every effort record embedded in the page (`slug`, `effort.slug`) parsed, so each
picker rung has its own row. Stored in `opencode-evidence.json` → `antigravity` (values, 95% intervals for the Elo rows, the Claude line's own rung
rows for the coverage test). Docs and terms came from the research report of the same day (`antigravity.google/docs/models`, `/docs/plans`,
`/docs/faq`, `/terms`, the three launch blogs). The AA pages carry no index version label; the same-day iteration-45 rows were taken as v5.0.2, and so are these.

### 30.1 What the arm can write

| Model | Picker rungs | Top rung | In-harness context | Cost position |
|---|---|---|---|---|
| Gemini 4 Neon | Low · Medium · High · Extra High | `xhigh` | 512K (docs/models); AA API record 1,000,000 | $3.00 / $15.00 per 1M tokens (Google Agent Platform list pricing, 8 Dec 2026) |
| Gemini 4 Carbon | Low · Medium · High | `high` (no Extra High) | n/p; AA 1,000,000 | $4.00 / $20.00 per 1M tokens from 1 Dec 2026 (most expensive of the three by list price) |
| Gemini 4 Hydrogen | Low · Medium · High · Extra High | `xhigh` | n/p; AA 1,000,000 | $1.50 / $7.50 per 1M tokens (cheapest; also vendor-stated executor in Orchestrator Settings) |

`Extra High` is `xhigh`: the docs list the selector Low/Medium/High/Extra with CLI `low`/`medium`/`high`/`xhigh`, and AA labels the same Neon and
Hydrogen rung `xhigh`. Opus 5.5 and Sonnet 5.5 offer Low/Medium/High only; no statement maps them to AA's `low`…`max` records, so the arm never writes them and
their AA rows are used only as the Claude line's own figures in the coverage test. **Orchestrator** (planner Neon High, executor Hydrogen High by default,
both configurable) is not a row: no independent measure of the pair exists.

### 30.2 Quota, privacy, region (not numbers the router uses)

Two quota groups, each with a Five Hour and a Weekly "Limit Remaining" shown as a percentage: Gemini Models (Neon, Carbon, Hydrogen, the Orchestrator's Gemini members)
and Claude and GPT models (Opus 5.5, Sonnet 5.5). Both are independent of Go's allowance and of Anthropic's windows. No numeric share exists, so no value ratio is
computed and none is invented. Terms §5: interactions are used to evaluate, develop and improve Google's products and ML technologies by default, staff may read
them, opt-out in Settings (the user has not confirmed which toggle; Settings › Account shows an "Enable telemetry" toggle, currently off, not proven to be the data-use control);
Claude models in Antigravity also fall under Anthropic's commercial terms (§8). The FAQ's ineligibility list for Google One AI plans includes Türkiye — flag before relying on the arm
if the account region differs.

### 30.3 Derived picks (`scripts/derive_antigravity_rows.py`, updated iteration-48)

Depth-class tier matching (iteration-48, matching the Claude line; AA Index v5.0.2, 8 Dec 2026: Hydrogen `xhigh` 54.1 (`high` 51.0) ~ Sonnet 5.5 `xhigh` 49.9; Carbon `high` 60.1 and Neon `xhigh` 61.5 ~ Opus 5.5 `xhigh` 57.5): `D ≤ 1` → **Hydrogen** `low` (fixed by depth rule; Haiku-class has no AA `low` row and CF1 does not compare capabilities at `D ≤ 1`, with Hydrogen `low` Index 26.9 unused); `D = 2` → **Hydrogen** `high` (fixed by depth rule); `D = 3` → best of **Carbon** `high` and **Neon** `xhigh` by `perf` over the row's anchors at those rungs (within 1.05 of the best, the cheaper model by Google's list price wins: Hydrogen $1.50/$7.50, then Neon $3/$15, then Carbon $4/$20; list prices are only the cost-order signal, Antigravity meters work done, not tokens). `↑` and `✓` below are historical iteration-46 markers; CF1 (iteration-47) replaced `✓` and the `D = 2` / `D ≤ 1` rows now emit Hydrogen.

| Row | Depth | Pick | `D=3` perf (Carbon `high` / Neon `xhigh`) |
|---|---|---|---|
| `agentic-code` | D=2 | Hydrogen `high` | — |
| `agentic-code` | D=3 | Neon `xhigh` | Neon 1.000, Carbon 0.969 |
| `terminal-tool` | D=2 | Hydrogen `high` | — |
| `terminal-tool` | D=3 | Neon `xhigh` | Neon 0.975, Carbon 1.000 (1.026× band → list price $3/$15 vs $4/$20 → Neon) |
| `deep-reasoning` | D=2 | Hydrogen `high` | — |
| `deep-reasoning` | D=3 | Neon `xhigh` | Neon 0.938, Carbon 0.985 (1.050× band → list price $3/$15 vs $4/$20 → Neon) |
| `knowledge-work` | D=2 | Hydrogen `high` | — |
| `knowledge-work` | D=3 | Neon `xhigh` | Neon 1.000, Carbon 0.757 |
| `workflow-automation` | D=2 | Hydrogen `high` | — |
| `workflow-automation` | D=3 | Neon `xhigh` | Neon 1.000, Carbon 0.981 |
| `long-context` | D=2 | Hydrogen `high` | — |
| `long-context` | D=3 | Neon `xhigh` | Neon 1.000, Carbon 0.612 |
| `research-synthesis` | D=2 | Hydrogen `high` | — |
| `research-synthesis` | D=3 | Carbon `high` | Carbon 0.982, Neon 0.896 |
| `science` | D=2 | Hydrogen `high` | — |
| `science` | D=3 | Neon `xhigh` | Neon 0.959, Carbon 0.965 (1.006× band → list price $3/$15 vs $4/$20 → Neon) |
| `doc-data-understanding` | D=2 | Hydrogen `high` | — |
| `doc-data-understanding` | D=3 | Neon `xhigh` | Neon 0.986, Carbon 1.000 (1.014× band → list price $3/$15 vs $4/$20 → Neon) |
| `other` | D≤1 | Hydrogen `low` | — |
| `other` | D=2 | Hydrogen `high` | — |
| `other` | D=3 | Neon `xhigh` | Neon 1.000, Carbon 0.977 |

Anchors per row: agentic-code TB 4.0 + FrontierCode-AA 2.0; terminal-tool TB 4.0; deep-reasoning HLE-Diamond + CritPt v2; knowledge-work AA-Briefcase (GDPval-AA exists for Carbon `high` only, 1732.7
[1708.4, 1757.0]; null for Neon and Hydrogen); workflow-automation AutomationBench-AA; long-context MLCR-AA (AA-LCR null for all three); research-synthesis Omniscience v1.1 accuracy and hallucination
rate; science HLE-Diamond + CritPt v2 + TB-Science; doc-data GDP.pdf; anything else the Index. Findings worth knowing:

- **The AutomationBench "different metric" warning in the research report does not hold.** AA's `automationBenchPartialScore` for Opus 5.5 `xhigh` is 65.0 and for Sonnet 5.5 `high` 59.4 — the figures SKILL.md already carries — so it is the same metric (Neon 79.3, Carbon 77.8, Hydrogen 76.1 at their top rungs).
- Hydrogen `low` is measured on AA (Index 26.9, TB 4.0 6.6), while Haiku 5.5 `low`/`medium` is unpublished (AA lists `max` 43 only); at `D ≤ 1`, CF1 does not compare capability rows (`OC › AG › CL` tie).
- At `D = 2`, Hydrogen `high` replaces Carbon `high` and Neon `high` so the Antigravity line matches `Sonnet 5.5 high`. `knowledge-work` `D = 2` moves from `AG † › OC † › CL` to `OC † › CL † › AG` (`GDPval-AA` is `n/p` for Hydrogen, and Sonnet 1631.9 / DeepSeek 1570.42 lead Hydrogen 1494.0 on `AA-Briefcase`); `research-synthesis` `D = 2` gains `†` (`AG † › OC = › CL`, since Sonnet leads accuracy 50.3 vs 48.2 while Hydrogen leads hallucination 8.7 vs 63.6); at `D = 3`, `research-synthesis` moves from Hydrogen `xhigh` to Carbon `high` (`AG › OC = › CL`, clean lead).
- The Claude AA rows on the same pages equal the figures the badge table already uses (Opus `xhigh` TB 59.6 / FC 44.2 / HLE-D 64.0 / CritPt 67.5 / TB-Science 61.9; Sonnet `high` 43.9 / 25.5 / 33.8 / 51.5 / 34.3); AA-Briefcase Elo drifts by up to 8 points since the 13 Nov / 1 Dec reads (Sonnet `high` 1631.9 vs 1634, `xhigh` 1733.6 vs 1742).

### 30.4 Not verified

The data-use opt-out's exact toggle; the Claude picker rungs against AA's; Carbon's and Hydrogen's in-harness context caps; per-model numeric quota; Google AI Pro availability in the user's region;
whether the Antigravity CLI quota and Gemini CLI quota are one pool.

<!-- derived:badges -->
## 31. The badge table, derived (Rule CF1 + TL1 + FR2, iteration-67)

Generated by `python scripts/derive_badges.py --markdown` from the `claude`, `antigravity` and `anchors` sections of `opencode-evidence.json` (AA v5.1.1 read 29 Dec 2026, score rows publish no interval; MLCR-AA on the new scale for all arms; Zapier AutomationBench and ARC-AGI-2 excluded until 5.6 rows publish; each model at the rung it writes). No figure is typed by hand and `scripts/check_antigravity.py` fails if this section drifts. Each cell lists the four lines (the Claude line, the Antigravity line, OpenCode `#1`, OpenCode Free — each at the rung it runs; where FR equals OpenCode `#1`, FR inherits the twin's mark directly in front of OC), every Step 2 anchor that at least two of them publish with the score and its ratio to the best, the mean ratio (perf) and the order. Clean `lead` = perf at least 1.05 × every other AND pairwise lead (>= 1.05 ×) on two or more agreeing anchors rating both the winner and each rival with none opposing (BD1); `†` = `R = 3` unopposed single-anchor lead (`low-confidence`); `=` / `tie` = within 1.05, unrated, or lacking two shared agreeing anchors against any rival at `R ≤ 2` (fixed order OpenCode Free, OpenCode, Antigravity, Claude, filtered at `D = 3` by Rule TL1: rated candidates with `perf < best / 1.5` cannot take the badge through the fixed order or a single-anchor tie). Official Terminal-Bench 4.1 uses per-vendor agent harnesses and lists Claude only at `max`, so it serves only as a within-arm sanity check (pool order DeepSeek 1214 57.0 > Muse Ember 1.1 47.3 > GLM-5.3 41.2 > Hy4 37.9 ≈ GLM-5.3-Flash 37.0 > MiMo-V2.6-Pro 27.0 > Flash 16.1; Gemini D=3 Neon 61.2 / Carbon 64.5 > Hydrogen 56.4), not a CF1 cross-arm anchor. The order is CF1 run on all four lines, then on the three left, then two left, so an arm that drops out (a stated limit, a gate) simply skips ahead.

Evidence sentences: name the arm that leads, the anchor(s), and `tie` or `low-confidence` as the table says (when `=` had a single-anchor leader at `R ≤ 2`, name that leader on its anchor in ≤ 12 words); a figure is quoted only from the table below.

### `agentic-code`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Opus 5.6 low | Helium high | Muse Ember 1.1 max | Muse Ember 1.1 max | TB 4.1 C 64.6→1.0 / A 58.6→0.907 / O 54.0→0.836 / F 54.0→0.836; FrontierCode-AA 2.0 C 54.35→1.0 / A 37.06→0.682 / O 29.73→0.547 / F 29.73→0.547 | 1.0 / 0.794 / 0.691 / 0.691 | **CL › AG › FR = › OC** |
| D=3 · R≤2 | Claude Opus 5.6 xhigh | Neon xhigh | Gemini 4 Argon high | Muse Ember 1.1 max | TB 4.1 C 68.7→1.0 / A 65.2→0.949 / O 58.1→0.846 / F 54.0→0.786; FrontierCode-AA 2.0 C 53.24→1.0 / A 44.41→0.834 / O 25.71→0.483 / F 29.73→0.558 | 1.0 / 0.892 / 0.664 / 0.672 | **CL › AG › FR = › OC** |
| D=2 · R=3 | Claude Opus 5.6 low | Helium high | Gemini 4 Argon high | Muse Ember 1.1 max | TB 4.1 C 64.6→1.0 / A 58.6→0.907 / O 58.1→0.899 / F 54.0→0.836; FrontierCode-AA 2.0 C 54.35→1.0 / A 37.06→0.682 / O 25.71→0.473 / F 29.73→0.547 | 1.0 / 0.794 / 0.686 / 0.691 | **CL › AG † › FR = › OC** |
| D=3 · R=3 | Claude Opus 5.6 xhigh | Neon xhigh | Gemini 4 Argon high | Muse Ember 1.1 max | TB 4.1 C 68.7→1.0 / A 65.2→0.949 / O 58.1→0.846 / F 54.0→0.786; FrontierCode-AA 2.0 C 53.24→1.0 / A 44.41→0.834 / O 25.71→0.483 / F 29.73→0.558 | 1.0 / 0.892 / 0.664 / 0.672 | **CL › AG › FR = › OC** |

### `terminal-tool`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Opus 5.6 low | Helium high | Muse Ember 1.1 max | Muse Ember 1.1 max | TB 4.1 C 64.6→1.0 / A 58.6→0.907 / O 54.0→0.836 / F 54.0→0.836 | 1.0 / 0.907 / 0.836 / 0.836 | **FR = › OC = › AG = › CL** (first stage: tie; Claude Opus 5.6 low leads on single anchor) |
| D=3 · R≤2 | Claude Opus 5.6 xhigh | Carbon high | Gemini 4 Argon high | Muse Ember 1.1 max | TB 4.1 C 68.7→1.0 / A 66.7→0.971 / O 58.1→0.846 / F 54.0→0.786 | 1.0 / 0.971 / 0.846 / 0.786 | **AG = › FR = › OC = › CL** (first stage: tie) |
| D=2 · R=3 | Claude Opus 5.6 low | Helium high | Gemini 4 Argon high | Muse Ember 1.1 max | TB 4.1 C 64.6→1.0 / A 58.6→0.907 / O 58.1→0.899 / F 54.0→0.836 | 1.0 / 0.907 / 0.899 / 0.836 | **CL † › OC = › AG † › FR** |
| D=3 · R=3 | Claude Opus 5.6 xhigh | Carbon high | Gemini 4 Argon high | Muse Ember 1.1 max | TB 4.1 C 68.7→1.0 / A 66.7→0.971 / O 58.1→0.846 / F 54.0→0.786 | 1.0 / 0.971 / 0.846 / 0.786 | **AG = › CL † › OC † › FR** (first stage: tie) |

### `deep-reasoning`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Opus 5.6 low | Helium high | DeepSeek V4.1 Flash max | Muse Ember 1.1 max | HLE-Diamond C 68.6→1.0 / A 57.1→0.832 / O 33.1→0.483 / F 29.0→0.423; CritPt v2 C 72.5→1.0 / A 63.5→0.876 / O 42.0→0.579 / F 46.5→0.641 | 1.0 / 0.854 / 0.531 / 0.532 | **CL › AG › FR = › OC** |
| D=3 · R≤2 | Claude Opus 5.6 xhigh | Carbon high | Gemini 4 Argon high | Muse Ember 1.1 max | HLE-Diamond C 74.8→1.0 / A 69.1→0.924 / O 56.7→0.758 / F 29.0→0.388; CritPt v2 C 73.5→1.0 / A 69.0→0.939 / O 52.5→0.714 / F 46.5→0.633 | 1.0 / 0.931 / 0.736 / 0.51 | **CL › AG › OC › FR** |
| D=2 · R=3 | Claude Opus 5.6 low | Helium high | Gemini 4 Argon high | Muse Ember 1.1 max | HLE-Diamond C 68.6→1.0 / A 57.1→0.832 / O 56.7→0.827 / F 29.0→0.423; CritPt v2 C 72.5→1.0 / A 63.5→0.876 / O 52.5→0.724 / F 46.5→0.641 | 1.0 / 0.854 / 0.775 / 0.532 | **CL › AG † › OC › FR** |
| D=3 · R=3 | Claude Opus 5.6 xhigh | Carbon high | Gemini 4 Argon high | Muse Ember 1.1 max | HLE-Diamond C 74.8→1.0 / A 69.1→0.924 / O 56.7→0.758 / F 29.0→0.388; CritPt v2 C 73.5→1.0 / A 69.0→0.939 / O 52.5→0.714 / F 46.5→0.633 | 1.0 / 0.931 / 0.736 / 0.51 | **CL › AG › OC › FR** |

### `knowledge-work`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Sonnet 5.6 high | Helium high | MiMo-V2.6-Flash default | Muse Ember 1.1 max | AA-Briefcase C 1604→0.86 / A 1653→1.0 / O 1487.0→0.556 / F 1568.0→0.76; GDPval-AA C 1712→1.0 / A n/p / O 1625.0→0.755 / F n/p | 0.93 / 1.0 / 0.655 / 0.76 | **FR = › OC = › AG = › CL** (first stage: tie; anchors disagree) |
| D=3 · R≤2 | Claude Sonnet 5.6 xhigh | Helium xhigh | GLM-5.3 max | Muse Ember 1.1 max | AA-Briefcase C 1665→0.757 / A 1751→1.0 / O 1491.0→0.366 / F 1568.0→0.517; GDPval-AA C 1754→1.0 / A n/p / O 1665.0→0.749 / F n/p | 0.879 / 1.0 / 0.558 / 0.517 | **AG = › FR = › CL › OC** (first stage: tie; anchors disagree) |
| D=2 · R=3 | Claude Sonnet 5.6 high | Helium high | GLM-5.3 max | Muse Ember 1.1 max | AA-Briefcase C 1604→0.86 / A 1653→1.0 / O 1491.0→0.565 / F 1568.0→0.76; GDPval-AA C 1712→1.0 / A n/p / O 1665.0→0.866 / F n/p | 0.93 / 1.0 / 0.715 / 0.76 | **FR = › OC = › AG † › CL** (first stage: tie; anchors disagree) |
| D=3 · R=3 | Claude Sonnet 5.6 xhigh | Helium xhigh | GLM-5.3 max | Muse Ember 1.1 max | AA-Briefcase C 1665→0.757 / A 1751→1.0 / O 1491.0→0.366 / F 1568.0→0.517; GDPval-AA C 1754→1.0 / A n/p / O 1665.0→0.749 / F n/p | 0.879 / 1.0 / 0.558 / 0.517 | **AG = › CL † › FR † › OC** (first stage: tie; anchors disagree) |

### `workflow-automation`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Opus 5.6 low | Helium high | DeepSeek V4.1 Flash max | Muse Ember 1.1 max | AutomationBench-AA C 79.41→0.986 / A 80.52→1.0 / O 75.77→0.941 / F 61.44→0.763 | 0.986 / 1.0 / 0.941 / 0.763 | **AG = › OC = › FR = › CL** (first stage: tie) |
| D=3 · R≤2 | Claude Opus 5.6 xhigh | Neon xhigh | Gemini 4 Argon high | Muse Ember 1.1 max | AutomationBench-AA C 85.73→0.961 / A 89.25→1.0 / O 76.56→0.858 / F 61.44→0.688 | 0.961 / 1.0 / 0.858 / 0.688 | **AG = › FR = › OC = › CL** (first stage: tie) |
| D=2 · R=3 | Claude Opus 5.6 low | Helium high | Gemini 4 Argon high | Muse Ember 1.1 max | AutomationBench-AA C 79.41→0.986 / A 80.52→1.0 / O 76.56→0.951 / F 61.44→0.763 | 0.986 / 1.0 / 0.951 / 0.763 | **AG = › OC = › CL † › FR** (first stage: tie) |
| D=3 · R=3 | Claude Opus 5.6 xhigh | Neon xhigh | Gemini 4 Argon high | Muse Ember 1.1 max | AutomationBench-AA C 85.73→0.961 / A 89.25→1.0 / O 76.56→0.858 / F 61.44→0.688 | 0.961 / 1.0 / 0.858 / 0.688 | **AG = › CL † › OC † › FR** (first stage: tie) |

### `long-context`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Sonnet 5.6 high | Hydrogen high | GLM-5.3-Flash max | Muse Ember 1.1 max | MLCR-AA C n/p / A 27.22→1.0 / O 11.67→0.429 / F 22.78→0.837 | n/p / 1.0 / 0.429 / 0.837 | **FR = › OC = › AG = › CL** (first stage: tie) |
| D=3 · R≤2 | Claude Sonnet 5.6 xhigh | Neon xhigh | GPT 6 Luna max | DeepSeek V4.1 Flash max | MLCR-AA C n/p / A 31.67→0.983 / O 26.11→0.81 / F 32.22→1.0 | n/p / 0.983 / 0.81 / 1.0 | **FR = › OC = › AG = › CL** (first stage: tie) |
| D=2 · R=3 | Claude Sonnet 5.6 high | Hydrogen high | GPT 6 Luna max | DeepSeek V4.1 Flash max | MLCR-AA C n/p / A 27.22→0.845 / O 26.11→0.81 / F 32.22→1.0 | n/p / 0.845 / 0.81 / 1.0 | **FR = › OC = › AG = › CL** (first stage: tie) |
| D=3 · R=3 | Claude Sonnet 5.6 xhigh | Neon xhigh | GPT 6 Luna max | DeepSeek V4.1 Flash max | MLCR-AA C n/p / A 31.67→0.983 / O 26.11→0.81 / F 32.22→1.0 | n/p / 0.983 / 0.81 / 1.0 | **FR = › OC = › AG = › CL** (first stage: tie) |

### `research-synthesis`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Opus 5.6 low | Hydrogen high | Muse Ember 1.1 max | Muse Ember 1.1 max | Omniscience accuracy C 74.17→1.0 / A 48.17→0.649 / O 24.97→0.337 / F 24.97→0.337; Omniscience hallucination C 36.26→0.239 / A 8.68→1.0 / O 24.17→0.359 / F 24.17→0.359 | 0.62 / 0.825 / 0.348 / 0.348 | **FR = › OC = › AG = › CL** (first stage: tie; anchors disagree) |
| D=3 · R≤2 | Claude Opus 5.6 high | Carbon high | Gemini 4 Argon high | Muse Ember 1.1 max | Omniscience accuracy C 74.93→1.0 / A 58.27→0.778 / O 48.3→0.645 / F 24.97→0.333; Omniscience hallucination C 34.71→0.123 / A 11.42→0.373 / O 4.26→1.0 / F 24.17→0.176 | 0.561 / 0.575 / 0.822 / 0.255 | **OC = › AG = › FR = › CL** (first stage: tie; anchors disagree) |
| D=2 · R=3 | Claude Opus 5.6 low | Hydrogen high | Gemini 4 Argon high | Muse Ember 1.1 max | Omniscience accuracy C 74.17→1.0 / A 48.17→0.649 / O 48.3→0.651 / F 24.97→0.337; Omniscience hallucination C 36.26→0.117 / A 8.68→0.491 / O 4.26→1.0 / F 24.17→0.176 | 0.559 / 0.57 / 0.826 / 0.256 | **FR = › OC = › AG = › CL** (first stage: tie; anchors disagree) |
| D=3 · R=3 | Claude Opus 5.6 high | Carbon high | Gemini 4 Argon high | Muse Ember 1.1 max | Omniscience accuracy C 74.93→1.0 / A 58.27→0.778 / O 48.3→0.645 / F 24.97→0.333; Omniscience hallucination C 34.71→0.123 / A 11.42→0.373 / O 4.26→1.0 / F 24.17→0.176 | 0.561 / 0.575 / 0.822 / 0.255 | **OC = › AG = › FR = › CL** (first stage: tie; anchors disagree) |

### `science`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Opus 5.6 low | Helium high | DeepSeek V4.1 Flash max | Muse Ember 1.1 max | HLE-Diamond C 68.6→1.0 / A 57.1→0.832 / O 33.1→0.483 / F 29.0→0.423; CritPt v2 C 72.5→1.0 / A 63.5→0.876 / O 42.0→0.579 / F 46.5→0.641; TB-Science C 65.7→1.0 / A 51.4→0.782 / O 41.4→0.63 / F 29.0→0.441 | 1.0 / 0.83 / 0.564 / 0.502 | **CL › AG › FR = › OC** |
| D=3 · R≤2 | Claude Opus 5.6 xhigh | Carbon high | Gemini 4 Argon high | Muse Ember 1.1 max | HLE-Diamond C 74.8→1.0 / A 69.1→0.924 / O 56.7→0.758 / F 29.0→0.388; CritPt v2 C 73.5→1.0 / A 69.0→0.939 / O 52.5→0.714 / F 46.5→0.633; TB-Science C 73.3→1.0 / A 65.7→0.896 / O 52.9→0.722 / F 29.0→0.396 | 1.0 / 0.92 / 0.731 / 0.472 | **CL › AG › OC › FR** |
| D=2 · R=3 | Claude Opus 5.6 low | Helium high | Gemini 4 Argon high | Muse Ember 1.1 max | HLE-Diamond C 68.6→1.0 / A 57.1→0.832 / O 56.7→0.827 / F 29.0→0.423; CritPt v2 C 72.5→1.0 / A 63.5→0.876 / O 52.5→0.724 / F 46.5→0.641; TB-Science C 65.7→1.0 / A 51.4→0.782 / O 52.9→0.805 / F 29.0→0.441 | 1.0 / 0.83 / 0.785 / 0.502 | **CL › AG † › OC › FR** |
| D=3 · R=3 | Claude Opus 5.6 xhigh | Carbon high | Gemini 4 Argon high | Muse Ember 1.1 max | HLE-Diamond C 74.8→1.0 / A 69.1→0.924 / O 56.7→0.758 / F 29.0→0.388; CritPt v2 C 73.5→1.0 / A 69.0→0.939 / O 52.5→0.714 / F 46.5→0.633; TB-Science C 73.3→1.0 / A 65.7→0.896 / O 52.9→0.722 / F 29.0→0.396 | 1.0 / 0.92 / 0.731 / 0.472 | **CL › AG › OC › FR** |

### `doc-data-understanding`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Opus 5.6 low | Hydrogen high | Muse Ember 1.1 max | Muse Ember 1.1 max | GDP.pdf C 42.0→0.977 / A 41.8→0.972 / O 43.0→1.0 / F 43.0→1.0 | 0.977 / 0.972 / 1.0 / 1.0 | **FR = › OC = › AG = › CL** (first stage: tie) |
| D=3 · R≤2 | Claude Opus 5.6 high | Carbon high | Muse Ember 1.1 max | Muse Ember 1.1 max | GDP.pdf C 42.2→0.981 / A 41.2→0.958 / O 43.0→1.0 / F 43.0→1.0 | 0.981 / 0.958 / 1.0 / 1.0 | **FR = › OC = › AG = › CL** (first stage: tie) |
| D=2 · R=3 | Claude Opus 5.6 low | Hydrogen high | Muse Ember 1.1 max | Muse Ember 1.1 max | GDP.pdf C 42.0→0.977 / A 41.8→0.972 / O 43.0→1.0 / F 43.0→1.0 | 0.977 / 0.972 / 1.0 / 1.0 | **FR = › OC = › AG = › CL** (first stage: tie) |
| D=3 · R=3 | Claude Opus 5.6 high | Carbon high | Muse Ember 1.1 max | Muse Ember 1.1 max | GDP.pdf C 42.2→0.981 / A 41.2→0.958 / O 43.0→1.0 / F 43.0→1.0 | 0.981 / 0.958 / 1.0 / 1.0 | **FR = › OC = › AG = › CL** (first stage: tie) |

### `anything else`

| D · R | Claude | Antigravity | OpenCode `#1` | OpenCode Free | anchors (score → ratio to the best) | perf C / A / O / F | order |
|---|---|---|---|---|---|---|---|
| D=2 · R≤2 | Claude Opus 5.6 low | Helium high | DeepSeek V4.1 Flash max | Muse Ember 1.1 max | Index v5.1.1 C 59.0→1.0 / A 50.0→0.847 / O 40.0→0.678 / F 37.0→0.627 | 1.0 / 0.847 / 0.678 / 0.627 | **FR = › OC = › AG = › CL** (first stage: tie; Claude Opus 5.6 low leads on single anchor) |
| D=3 · R≤2 | Claude Opus 5.6 high | Neon xhigh | DeepSeek V4.1 Flash max | Muse Ember 1.1 max | Index v5.1.1 C 61.0→1.0 / A 59.0→0.967 / O 40.0→0.656 / F 37.0→0.607 | 1.0 / 0.967 / 0.656 / 0.607 | **AG = › CL = › FR = › OC** (first stage: tie) |
| D=2 · R=3 | Claude Opus 5.6 low | Helium high | DeepSeek V4.1 Flash max | Muse Ember 1.1 max | Index v5.1.1 C 59.0→1.0 / A 50.0→0.847 / O 40.0→0.678 / F 37.0→0.627 | 1.0 / 0.847 / 0.678 / 0.627 | **CL † › AG † › OC † › FR** |
| D=3 · R=3 | Claude Opus 5.6 high | Neon xhigh | DeepSeek V4.1 Flash max | Muse Ember 1.1 max | Index v5.1.1 C 61.0→1.0 / A 59.0→0.967 / O 40.0→0.656 / F 37.0→0.607 | 1.0 / 0.967 / 0.656 / 0.607 | **AG = › CL † › OC † › FR** (first stage: tie) |

### Variants

- **D = 3 read-only analysis on a flagship tag (Claude line Opus 5.6 `high`)**: agentic-code D=3 R=≤2: CL › AG › FR = › OC -> FR = › OC = › AG = › CL; agentic-code D=3 R=3: CL › AG › FR = › OC -> CL † › AG › FR = › OC; deep-reasoning D=3 R=≤2: CL › AG › OC › FR -> AG = › CL › OC › FR; deep-reasoning D=3 R=3: CL › AG › OC › FR -> AG = › CL › OC › FR; workflow-automation D=3 R=≤2: AG = › FR = › OC = › CL -> FR = › OC = › AG = › CL; workflow-automation D=3 R=3: AG = › CL † › OC † › FR -> AG † › CL † › OC † › FR
- **Rule M1 (`max` on the flagship line, D = 3 and R = 3)**: terminal-tool D=3 R=3: AG = › CL † › OC † › FR -> CL † › AG † › OC † › FR; deep-reasoning D=3 R=3: CL › AG › OC › FR -> CL † › AG › OC › FR
<!-- /derived:badges -->

### 31.1 TL1 trail guard at `D = 3` (iteration-55) and what moved against iteration-46

Rule **TL1** (`iteration-55`): at `D = 3` (any `R`), a candidate rated on the row's anchors whose `perf < best / 1.5` (strict `<`) cannot take the badge through the fixed order or a single-anchor tie; the order runs among arms within 1.5× of best, marks unchanged (`=`, `†`). Unrated arms (`long-context` OpenCode `n/p`) and `D ≤ 2` are unchanged. Across all 32 `D = 3` cells (20 base + 12 NC1), 3 `D = 3, R ≤ 2` base cells flip from OpenCode to Antigravity (all other 29 cells stay):

| Cell (`D = 3, R ≤ 2`) | Anchor(s) | Perf `CL / AG / OC` | Old order | New order (`TL1`) |
|---|---|---|---|---|
| `terminal-tool` | TB 4.0 (Neon 1.00, Opus 0.937, GLM-5.3-Flash 0.516) | `0.937 / 1.0 / 0.516` | `OC = › AG = › CL` | **`AG = › CL = › OC`** |
| `doc-data-understanding` | GDP.pdf (Neon 1.00, Sonnet 0.879, DeepSeek 0.614) | `0.879 / 1.0 / 0.614` | `OC = › AG = › CL` | **`AG = › OC = › CL`** |
| `other` | Index v5.0.2 (Neon 1.00, Sonnet 0.811, DeepSeek 0.527) | `0.811 / 1.0 / 0.527` | `OC = › AG = › CL` | **`AG = › CL = › OC`** |

`OC` OpenCode · `AG` Antigravity · `CL` Claude · `†` low-confidence · `=` tie. The old table had four columns; the new one shows `D = 3` once because the `R ≤ 2` and `R = 3` cells are identical (the derive script asserts it).

| Dominant capability | `D=2` `R≤2` | `D=3` `R≤2` | `D=2` `R=3` | `D=3` `R=3` |
|---|---|---|---|---|
| `agentic-code` | OC† → AG = | CL → AG = | OC† → AG = | CL → AG = |
| `terminal-tool` | OC† → AG † | OC† → AG † | CL† → CL † | CL† → AG † |
| `deep-reasoning` | OC → AG | CL → AG = | CL → AG | CL → AG = |
| `knowledge-work` | OC† → AG † | OC† → CL † | CL† → AG † | CL† → CL † |
| `workflow-automation` | OC† → AG † | OC† → AG † | OC† → AG † | OC† → AG † |
| `long-context` | OC† → OC = | OC† → OC = | OC† → OC = | OC† → OC = |
| `research-synthesis` | OC† → AG | OC† → AG † | CL† → AG | CL† → AG † |
| `science` | OC → AG | CL → AG = | CL → AG | CL → AG = |
| `doc-data-understanding` | OC† → AG † | OC† → AG † | CL† → AG † | CL† → AG † |
| anything else | OC† → AG † | OC† → AG † | OC† → AG † | OC† → AG † |

### 31.2 How the rows were checked (8 December 2026)

Plain GETs of `artificialanalysis.ai/models/<slug>` for Claude Sonnet 5.5, Claude Opus 5.5, Gemini 4 Neon, Carbon and Hydrogen (embedded `initialModels` records, every effort record): all 214 Claude and Gemini figures in `opencode-evidence.json` equal the live records, 0 differences. The OpenCode `#1` rows (DeepSeek V4.1 Flash 1017 Max, GLM-5.3-Flash Max, GLM-5.3 Max, Tencent Hy4, Gemini 4 Argon High) equal the live records on every non-Elo anchor; the Briefcase and GDPval-AA Elo points of GLM-5.3-Flash, GLM-5.3, Hy4, Argon and MiMo-V2.6-Flash moved up to 16 points since the 1 Dec read and are not read by any cell (the knowledge-work `#1` is DeepSeek, whose two Elo rows are unchanged). AA lists only the Max record of Claude Haiku 5.5 and Claude Fable 5.2, so their `low`/`medium`/`high` rows stay n/p; no cell depends on them (Haiku runs only at `D ≤ 1`, Fable only behind a gate that leaves one arm).

### 31.3 Not verified

The picker rungs of Antigravity's own Claude models against AA's (the arm never writes one); Claude rows at rungs AA does not publish (Haiku 5.5 `low`/`medium`, Fable 5.2 `high`); Antigravity and Claude quota sizes (percent only); MLCR-AA on the pool's own models at the new scale (the long-context cells are ties for that reason); the Elo drift of non-`#1` models above.

---

## 32. External second-source & vendor rows (9 December 2026, iteration-50)

Stored under `opencode-evidence.json` → `external` with source URL, benchmark/version, source model name, rung label, score, interval, source date, fetch date, evaluator, and `harness` flag (`uniform` vs `vendor-agent`).

### 32.1 Harness comparability & CF1 role

| Source | Benchmark & version | Evaluator | Harness | CF1 role |
|---|---|---|---|---|
| `zapier.com/benchmarks` | AutomationBench `1.5.3` (`pass^5`, 100 × 5) | Zapier (owner) | `uniform` | **Second `workflow-automation` anchor** (rung-exact for CL & AG; `GLM-5.3-Flash` absent/`n/p`; pairwise clean lead keeps `R ≤ 2` `OC = › AG › CL`) |
| `terminal-bench.ai` | Terminal-Bench `4.1` | Laude / Stanford / Harbor | `vendor-agent` (`Claude Code` / `Antigravity CLI` / `mini-swe-agent`) | **Within-arm sanity check only** (differs in harness per arm; Claude listed only at `max`) |
| `anthropic.com/claude-sonnet-5-5` | TB 4.0, FC 1.1, GDPval-AA v2.1, Briefcase v1.1, HLE, OSWorld 2.1 | Anthropic (vendor) | `vendor-agent` | **Vendor evidence only** (non-decisive; unstated rungs on GDPval-AA/Briefcase) |
| `arcprize.org/leaderboard` | ARC-AGI-2 (`v2_Semi_Private`) | ARC Prize | `uniform` | **Anchor refresh** (Opus 5.5 `High` 93.33, `XHigh` 92.50 [D=3 rung], `Max` 91.67 [M1]; DeepSeek 1017 `78.1`, GLM-5.3-Flash `65.8`, Argon `91.3`) |
| `vals.ai/benchmarks/terminal-bench-science` | Terminal-Bench-Science `0.1` | Vals AI | `uniform` (`Mini-SWE-agent`) | **Recorded external check** (same version as AA; single-rung pool flips vs AA, Claude/AG `n/p`) |

### 32.2 Zapier AutomationBench 1.5.3 (`pass^5` / Mastery / cost per task, captured 9 Dec 2026)

Absent (`n/p`, no substitution): `GLM-5.3-Flash`, `GLM-5.3`, `Hy4`, `MiMo-V2.6-Pro`, `MiMo-V2.6-Flash`.

- **Gemini 4 Neon:** `XHigh` **71%** (26.4%, $2.15) · `High` 55% (29.0%, $1.25) · `Medium` 45% (30.3%, $0.75) · `Low` 43% (33.1%, $0.47).
- **Gemini 4 Carbon:** `High` **45%** (22.5%, $4.52\*) · `Medium` 37% (19.4%, $2.90\*) · `Low` 35% (17.6%, $1.40\*).
- **Gemini 4 Hydrogen:** `High` **44%** (23.9%, $0.64) · `Medium` 36% (24.2%, $0.35) · `Low` 19% (14.6%, $0.19).
- **Gemini 4 Argon:** `High` **28%** (17.0%, $2.47\*) · `Medium` 22% (14.5%, $1.47\*) · `Low` 17% (11.1%, $0.88\*).
- **Claude Fable 5.2:** `Max` **45%** (21.2%, $5.27) · `XHigh` 38% (22.9%, $2.88) · `High` 32% (21.2%, $2.24) · `Medium` 28% (19.8%, $1.83) · `Low` 23% (16.2%, $1.76).
- **Claude Sonnet 5.5:** `Max` **35%** (19.8%, $1.11) · `XHigh` 17% (12.4%, $0.53) · `High` **8%** (6.0%, $0.42) · `Medium` 3% (2.5%, $0.33) · `Low` 3% (2.4%, $0.32).
- **Claude Opus 5.5:** `Max` **27%** (18.4%, $1.58) · `XHigh` **23%** (16.8%, $1.07) · `High` 14% (11.4%, $0.91) · `Medium` 15% (12.1%, $0.84) · `Low` 11% (10.0%, $0.66).
- **Claude Haiku 5.5:** `Max` 6% (3.8%, $0.06) · `XHigh` 6% (4.2%, $0.04) · `High` 3% (2.3%, $0.03) · `Medium` 2% (1.5%, $0.02) · `Low` 0% (0.0%, $0.02).
- **OpenCode / others:** Kimi K3.1 Pro `Max` 45% (19.0%, $0.77) · `High` 17% · `Low` 3%; Gemini 3.8 Flash `High` 18% · `Medium` 12% · `Low` 4%; DeepSeek V4.1 Flash `Max` 14% (6.9%, $0.08) · `High` 11% · `None` 2%.

*iteration-51 resolution (Rule SX1):* On the three capability rows where the effort curves are sharpest (`agentic-code`, `terminal-tool`, `workflow-automation`), Sonnet 5.5 at `D = 2` now runs at `xhigh` instead of `high`: Zapier AutomationBench 1.5.3 `pass^5` climbs from `High` 8 (USD 0.42/task) to `XHigh` 17 (USD 0.53/task) and `Max` 35 (USD 1.11/task), AA Terminal-Bench 4.0 climbs from `high` 43.9 to `xhigh` 57.1, AA FrontierCode-AA 2.0 from `high` 25.5 to `xhigh` 35.6, and AA AutomationBench-AA from `high` 59.4 to `xhigh` 65.5. `max` stays out under Rule E1 (`Sonnet 5.5 · max` is dominated by `Opus 5.5 · xhigh`, and Anthropic's own FrontierCode 1.1 Main table puts Sonnet `Xhigh` 52.1 above `Max` 46.2), and every other tag at `D = 2` keeps `high`.

### 32.3 Official Terminal-Bench 4.1 board (`terminal-bench.ai`, verified 9 Dec 2026)

| Model | Rung | Harness | Score ± 95% CI | Date |
|---|---|---|---|---|
| Opus 5.5 | `max` | Claude Code | 65.8% ± 3.1 | 2026-09-22 |
| Fable 5.2 | `max` | Claude Code | 65.8% ± 2.8 | 2026-11-09 |
| Gemini 4 Carbon | `high` | Antigravity CLI | 64.5% ± 3.2 | 2026-10-28 |
| Sonnet 5.5 | `max` | Claude Code | 63.9% ± 3.0 | 2026-09-28 |
| Gemini 4 Neon | `xhigh` | Antigravity CLI | 61.2% ± 2.8 | 2026-11-18 |
| Kimi K3.1 Pro | `max` | Claude Code | 59.7% ± 4.2 | 2026-10-24 |
| Gemini 4 Hydrogen | `high` | Antigravity CLI | 56.4% ± 3.0 | 2026-11-12 |
| Gemini 4 Argon | `high` | Antigravity CLI | 55.5% ± 2.8 | 2026-09-30 |
| GLM 5.4 | `max` | Claude Code | 44.2% ± 3.4 | 2026-12-02 |
| GLM-5.3 | `max` | Claude Code | 41.2% ± 3.3 | 2026-08-14 |
| Haiku 5.5 | `max` | Claude Code | 40.0% ± 3.6 | 2026-10-07 |
| DeepSeek V4.1 Flash 1017 | `max` | Claude Code | 38.5% ± 3.8 | 2026-10-17 |
| Hy4 | `max` | Claude Code | 37.9% ± 3.5 | 2026-11-04 |
| GLM-5.3-Flash | `max` | Claude Code | 37.0% ± 3.6 | 2026-08-26 |
| MiMo V2.6 Pro | `none` | mini-swe-agent | 27.0% ± 3.6 | 2026-09-22 |
| MiMo V2.6 Flash | `none` | mini-swe-agent | 16.1% ± 3.4 | 2026-09-22 |

Within-arm sanity check: OpenCode pool order (`GLM-5.3` 41.2 > `DeepSeek 1017` 38.5 ≈ `Hy4` 37.9 ≈ `GLM-5.3-Flash` 37.0 > `MiMo-V2.6-Pro` 27.0 > `Flash` 16.1) and Gemini depth separation (`Carbon` 64.5 / `Neon` 61.2 > `Hydrogen` 56.4) hold; cross-arm comparison is excluded because the harness differs and Claude has no `high`/`xhigh` row.

### 32.4 Anthropic vendor table & AA live re-check (9 Dec 2026)

- **Anthropic `claude-sonnet-5-5` (28 Sep 2026, `vendor-agent`, non-decisive):** TB 4.0 Sonnet 5.5 70.6 (rung unstated), Opus 5.5 66.4 (`Xhigh`), Sonnet 5 10.3; FrontierCode 1.1 (Main, ≠ 2.0) Sonnet Xhigh 52.1 / Max 46.2, Opus 54.4; GDPval-AA v2.1 Sonnet 1844 / Opus 1846; AA-Briefcase v1.1 Sonnet 1811 / Opus 1822; HLE with tools Sonnet 64.5 / Opus 67.7; OSWorld 2.1 Sonnet 80.1 / Opus 81.8. Footnote 2 states AA ran GDPval-AA and AA-Briefcase on a pre-release Sonnet 5.5 deployment with a structured-output bug (since fixed).
- **Live AA GETs (9 Dec 2026):** `claude-sonnet-5-5` (`releaseDate` 2026-09-28) and `claude-opus-5-5` (2026-09-22) match the 8 Dec evidence identically at every router rung: Sonnet `high` GDPval-AA `1552` [1531.87, 1572.14] / Briefcase `1631.89` [1623.48, 1641.42]; Sonnet `xhigh` `1744.75` [1723.02, 1766.47] / `1733.6` [1724.52, 1743.43]; Opus `xhigh` `1838.59` [1817.22, 1859.97] / `1755.46` [1746.75, 1765.37]. AA prints no per-eval update date and no bug/re-run notice on the model pages, eval pages or `/changelog` → **vendor claim unconfirmed**; vendor 1844 / 1811 remain non-decisive.

### 32.5 ARC-AGI-2 & Vals TB-Science v0.1 (`uniform`, verified 9 Dec 2026)

- **ARC-AGI-2 (`arcprize.org/leaderboard`):** Opus 5.5 `High` **93.33%** (card headline), `XHigh` **92.50%** (router D=3 rung; evidence anchor updated `91.7 → 92.5`), `Max` **91.67%** (M1 rung; old 91.7); DeepSeek V4.1 Flash 1017 `Max` **78.1%** (2026-10-17); GLM-5.3-Flash `Max` **65.8%** (2026-08-26); Gemini 4 Argon `High` **91.3%** (2026-10-13).
- **Vals TB-Science v0.1 (`vals.ai/benchmarks/terminal-bench-science`, page `Updated 12/3/2026`, `Mini-SWE-agent`):** GLM-5.3 `Max` **5.71%**, MiMo-V2.6-Flash `default` **4.29%**, MiMo-V2.6-Pro `default` **2.86%**, GLM-5.3-Flash `Max` **2.86%**, DeepSeek V4.1 Flash `Max` **1.43%** (flips AA's DeepSeek 12.9 > GLM-5.3-Flash 4.8 ordering); Gemini 4 Argon `High` **48.57%**; Sonnet 5.5 **50.00%** and Opus 5.5 **50.00%** (rung `n/p`).

---

## 33. Revision watch (updated 17 December 2026, iteration-64)

Checked by plain GET on 17 Dec 2026 (`models.dev/api.json`, `opencode.ai/console/go`, `https://artificialanalysis.ai/models/deepseek-v4-1-flash`). Note: `deepseek-v4-1-flash-1214` returns HTTP 404 — AA moved `deepseek-v4-1-flash` (HTTP 200) to **"DeepSeek V4.1 Flash 1214"** and flagged `deepseek-v4-1-flash-1017` deprecated. See §38 for the applied 1214 anchors and 1017 fallback anchors.

### 33.1 DeepSeek V4.1 Flash: served vs measured

| Surface | Revision | Notes |
|---|---|---|
| Go (`opencode-go/deepseek-v4.1-flash`, `models.dev`, `console/go`) | **1214** | Released / updated `2026-12-14`, canonical `deepseek/deepseek-v4.1-flash-1214`; 1M context, 384k output, USD 0.15 / 0.60, USD 100 cap (43,300 req / 5 h; Go Plus USD 200 / 86,700) |
| AA (`deepseek-v4-1-flash`) / Vals TB 4.1 / official TB 4.1 | **1214** | AA `deepseek-v4-1-flash` HTTP 200 (read 17 Dec: 13 anchors at Max); Vals TB 4.1 (44.95%); official TB 4.1 (57.0%) |
| AA TB 4.0 / GDPval / LCR / MMMU-Pro / Vals TB 4.0 / Arena / ARC / Zapier | **1017 fallback** | Nearest same-family measurement until 1214 rows publish on those boards (§38) |

### 33.2 Zen DeepSeek build map (`models.dev`, provider `opencode`)

| Zen id | Build (`canonical_model_id`) | Status / pricing (17 Dec 2026) |
|---|---|---|
| `deepseek-v4.1-flash` | **1214** (`deepseek/deepseek-v4.1-flash-1214`) | Paid, USD 0.12 / 0.48, 1M / 384k |
| `deepseek-v4.1-flash-ultra-fast` | **1214** (`deepseek/deepseek-v4.1-flash-1214`) | Paid, USD 1.20 / 4.80, 1M / 384k |
| `deepseek-v4.1-flash-fast` | **1214** (`deepseek/deepseek-v4.1-flash-1214`) | Paid, `2026-12-15`, USD 0.60 / 2.40, 1M / 384k |
| `deepseek-v4.1-flash-free` | **1214** (`deepseek/deepseek-v4.1-flash-1214`) | Free twin (`FR1`), USD 0, 200k / 32k — same build Go serves |

### 33.3 Refresh trigger & re-derivation checklist

Run `python scripts/revision_watch.py` before an OpenCode update check. Watch for missing 1214 anchors when:
1. `https://artificialanalysis.ai/models/deepseek-v4-1-flash` adds `TB 4.0`, `GDPval-AA`, `AA-LCR` or `MMMU-Pro`, **or**
2. `vals.ai/benchmarks/terminal-bench-4`, `lmarena-ai/leaderboard-dataset`, or `arcprize.org/leaderboard` publishes a `1214` row for DeepSeek V4.1 Flash.

When triggered, update `skill/opencode-evidence.json` and `skill/opencode-benchmarks.md`, then re-derive and verify:
- `python scripts/derive_opencode_rows.py`
- `python scripts/derive_badges.py` (update §31 via `--sync` and `SKILL.md` via `--table`)
- `python scripts/derive_goldens.py`

### 33.4 Iteration-70 check (22 December 2026)

Read 22 Dec 2026 from the iteration-70 AA pull (`kanit.csv`, §42): the AA DeepSeek page is the **1214** build and its Max rows refreshed in the v5.1 image; Go's served revision is unchanged (**1214** since 2026-12-14, `pool_revisions`). No new served-revision change is recorded. The 1017 fallback anchors stay only where 1214 publishes no row (Vals TB 4.0 side table, GDPval-AA, AA-LCR). Next trigger unchanged (§33.3).

---

## 34. Iteration-58 — subagent-split & Orchestrator (15 Dec 2026)

- **Independent evidence verdict:** **none found** for any main+cheaper-subagent or Orchestrator pair (`artificialanalysis.ai/agents/coding-agents`, `tbench.ai`, `opencode-evidence.json` §30.1). Anthropic's multi-agent research eval (13 Jun 2025, 90.2% over single Opus 4 at ~15× token cost) is internal research-domain vendor data, and Google's Orchestrator claims ("faster, fewer tokens") are internal vendor claims; vendor evidence is non-decisive, so **SUB4** bars any suffix from affecting CF1 perf, ties, the badge or `Evidence:`.
- **SUB1 (read-only exploration split):** **partial independent** evidence on reading comprehension (AA-LCR: Haiku 5.5 77 vs Sonnet 5.5 78, `SKILL.md` H1 note), **but** Haiku 5.5 trails widely on agentic tool loops (AA Terminal-Bench 4.0: 22 vs 44; AutomationBench-AA: 34 vs 59). Therefore SUB1 is restricted to read-only exploration (`find`, `read`, `map`, `summarise` with no edits) at `D >= 2`, `R <= 2`, `W >= 2`, `C >= 2` on `agentic-code`, `long-context` or `research-synthesis` (`Haiku 5.5 medium`, E8 cap), never for edits, diagnosis, verifying the edited artefact or judgement; and the auto extras line instructs per-call `model: haiku` rather than `CLAUDE_CODE_SUBAGENT_MODEL` (which forces custom subagents, edits included, and does not move built-in Explore/Plan without `_FORCE=1`).
- **SUB3 (Antigravity Orchestrator, narrow):** documented mechanism (`antigravity.google/docs/models`, read 15 Dec 2026: single-agent planner/executor handoff in one conversation, no parallelism, defaults Gemini 4 Neon High / Gemini 4 Hydrogen High under **Settings** > **Models** > **Orchestrator Settings**); no independent pair measure exists (§30.1). Emitted only when a task routes to `opusplan` (Step 4).
- **SUB2 (Opus main + Sonnet subagents for mechanical `ultracode` fan-out) — PARKED:** not implemented. Rests solely on Anthropic's teammate advice (`Use Sonnet for teammates`) while Cognition's shared-context argument cuts the other way and **no independent measurement exists**.
- **Text moved from `SKILL.md` (byte budget):** §14.5 already holds the comparable/replaced AA Index v5 anchor lists (moved out of `SKILL.md` Step 2); Step 2 `latency-volume` keeps its measured figures (`142 tok/s` 1017 / `222 tok/s`, `1.1 s` TTFT earlier / `49.4 s` AA first answer token) in the Step 2 row and Step 4-OC rather than repeating them in the Step 6 badge paragraph; `parallel-independent` stays marked inert.

---

## 35. Iteration-59 — the 15 December 2026 benchmark refresh

Sources are the saved 15 Dec 2026 audit files (`matrix.csv`, `anchor-diff.csv`, `arena-agent-rows.csv`, `arc-cards.csv`, `vals-tb4-rows.csv`, `new-builds.md`, saved `raw/` pages and `fetch-log.txt`); 10 changed values were re-checked by plain GET against those URLs (MLCR GLM-5.3-Flash / GLM-5.3 / Sonnet 5.5 / Opus 5.5 / DeepSeek 1017, AA-Briefcase, GDPval-AA, Arena Agent HF rows, ARC board, Vals TB 4.0 — all matched). No web re-fetch of the audit, no cold run.

### 35.1 MLCR-AA — option (b): new scale for all three arms, old scale retired

Every row was re-read on the live new-scale MLCR-AA; the old-scale values moved to `anchors["MLCR-AA"].retired` (date 2026-12-15, reason recorded). Coverage at router rungs: Claude Sonnet 5.5 `high` 18.9 / `xhigh` 20.6, Opus 5.5 `xhigh` 25.0 / `max` 27.8; Antigravity Hydrogen `high` 27.2, Neon `xhigh` 31.7, Carbon `high` 19.4 — present, no `STOP`; pool rows: GLM-5.3-Flash 11.7, GLM-5.3 17.2, Muse Spark 1.3 13.9, Kimi K3 21.7, MiMo-V2.6-Pro 12.8, MiniMax M3 4.4, GPT 6 Luna 26.1, Grok 4.7 20.0, GLM-5.3-Flash 11.7, MiMo-V2.6-Flash 11.7, DeepSeek V4.1 Flash 26.7, Gemini 4 Argon 13.9, Qwen3.8 Max 20.0, Kimi K3.1 Pro 38.3, Qwen4 Max 19.4, Hy4 32.8, GLM-5.4 20.6, MiniMax M4 33.9; n/p: Qwen3.8 Flash, DeepSeek V4 Pro, Kimi K2.7 Code, Qwen3.7 Plus; Claude Haiku 5.5 15.0, Gemini 3.8 Flash 10.6, MiniMax M3.1 Flash 16.7.

| Retired old-scale MLCR-AA row | Old | New (15 Dec) |
|---|---|---|
| GLM-5.3-Flash | 51.1 | 11.7 |
| GLM-5.3 | 48.3 | 17.2 |
| Muse Spark 1.3 | 43.3 | 13.9 |
| Kimi K3 | 38.3 | 21.7 |
| MiMo-V2.6-Pro | 18.3 | 12.8 |
| MiniMax M3 | 17.2 | 4.4 |
| GPT 6 Luna | 16.1 | 26.1 |
| Grok 4.7 | 15.0 | 20.0 |
| Claude Opus 5.5 | 66.7 | 27.8 |
| Claude Sonnet 5.5 | 75.0 | 41.7 |
| DeepSeek V4.1 Flash (previous revision) | 22.8 | 26.7 (1017, new scale) |

### 35.2 Changed values applied to `opencode-evidence.json`

- **AA-Briefcase Elo drift + precision (19 base rows, every arm rung):** Opus 1807→1790.40, Sonnet 1823→1804.66, Haiku 1578→1567.52; Argon 1486→1480.86, Gemini 3.8 Flash 1203→1205.15, Grok 4.7 1644→1629.73, Hy4 1446→1442.80, Kimi K3 1501→1493.45, GLM-5.3 1510→1493.58, GLM-5.3-Flash 1454→1445.61, GLM-5.4 1653 unchanged, MiMo-Pro 1516→1508.50, MiMo-Flash 1495→1486.91, MiniMax M3 1091→1088.59, MiniMax M3.1 Flash 1474→1471.80, MiniMax M4 1629→1627.05, Muse Spark 1.3 1583→1581.34, Qwen3.8 Max 1621→1594.22, Qwen4 Max 1686→1679.30; DeepSeek V4.1 Flash 1570.42 unchanged. Antigravity arm rows: Neon `xhigh` 1696.6→1691.95, `high` 1631.4→1627.62, `medium` 1516.4→1516.87, `low` 1294.5→1291.48; Hydrogen `xhigh` 1566.1→1561.99, `high` 1494.0→1495.93, `medium` 1295.6→1295.03, `low` 948.3→947.16; Carbon exact decimals (≤0.6 pt). Claude arm rows: Opus `high` 1679.7→1675.32, `xhigh` 1755.5→1753.01, `max` 1794.4→1790.4; Sonnet `high` 1631.9→1627.87, `xhigh` 1733.6→1729.5.
- **GDPval-AA Elo drift + precision (16 base rows):** Opus 1866→1866.27, Sonnet 1839→1837.82, Haiku 1620→1629.15; Argon 1623→1636.15, Gemini 3.8 Flash 1436→1447.06, Grok 4.7 1715→1719.17, Kimi K3 1537→1521.12, GLM-5.3 1653→1658.58, GLM-5.3-Flash 1647→1649.45, MiMo-Pro 1686→1692.43, MiMo-Flash 1611→1620.98, MiniMax M3 1245→1252.48, MiniMax M3.1 Flash 1458→1469.24, Muse Spark 1.3 1684→1680.99, GPT 6 Luna 1437→1446.36, Qwen3.8 Max 1671→1677.99; DeepSeek 1745.77 unchanged. Claude arm rungs: Opus `high` 1710.4→1710.06, `xhigh` 1838.6→1837.41, `max` 1866.3→1866.27; Sonnet `high` 1552→1550.89, `xhigh` precision only.
- **Precision / suite updates:** AA TB 4.0 Gemini 3.8 Flash 20.0→19.7, Qwen3.8 Max 39.0→38.9, MiMo-V2.6-Flash 23.0→22.7, DeepSeek V4 Pro 14.0→14.1; AA-HLE-Diamond + Gemini 3.8 Flash 47.8; CritPt v2 + Gemini 3.8 Flash 18.3; AA-LCR Gemini 3.8 Flash 81.0→81.3; AA-SciCode 57.0→56.6; AA AutomationBench Gemini 3.8 Flash 60.0→59.9, Qwen3.8 Max 56.0→56.2; Harvey LAB Opus 91.2→90.0, Sonnet 93.1→92.1, Haiku 89.9→87.7, Kimi K3 94.6→93.0.
- **ARC-AGI-2 anchor population (for CF1, §35.4):** base rows Argon 91.3→91.25, DeepSeek V4 Pro 61.3→61.25, Kimi K3 60.4→60.42, GPT 6 Luna 59.3→59.31; added DeepSeek V4.1 Flash 78.06, GLM-5.3-Flash 65.83, Grok 4.7 61.39, Gemini 3.8 Flash 89.17, Sonnet 5.5 83.89, Haiku 5.5 30.69; Claude arm Opus `high` 93.33 / `xhigh` 92.50 / `max` 91.67, Sonnet `low` 24.03 / `medium` 32.78 / `high` 67.36 / `xhigh` 83.89 / `max` 83.89; Antigravity Neon `low` 93.75 / `medium` 93.75 / `high` 93.33 / `xhigh` 93.75, Carbon `low` 49.58 / `medium` 94.17 / `high` 92.08, Hydrogen `low` 65.83 / `medium` 89.17 / `high` 90.0 / `xhigh` 92.50.
- **New board rows:** Vals TB 4.0 GLM-5.4 41.92, MiniMax M4 44.95; Arena Agent (HF dataset, published 2026-12-12, 31 external rows with rungs as written) scores: Opus 5.5 Max 25.97 (High 18.12), Sonnet 5.5 Max 17.48 (High 11.09), Argon High 12.57, MiniMax M3 −13.75, Qwen4 Max xHigh 5.38, Hy4 5.55, Kimi K3.1 Pro Max 5.33, GLM-5.3-Flash −4.59, Grok 4.7 xHigh 2.04, MiMo-Pro −0.03, Gemini 3.8 Flash High 2.31, Muse Spark 1.3 Max 1.07, DeepSeek V4.1 Flash 1017 Max −0.44, Qwen3.8 Max −1.02, GPT 6 Luna Max −0.56, MiMo-Flash −2.15, Haiku 5.5 High −0.41, Kimi K3 Max 0.45, GLM-5.3 Max −0.40, **new GLM-5.4 Max 0.54**, **new MiniMax M4 8.51**; cost p50 (USD): Opus 5.5 7.927, Sonnet 5.5 4.906 (High 1.006), Argon 1.225, M3 0.392, Qwen4 Max 1.910, Hy4 0.574, K3.1 Pro 1.510, GLM-5.3-Flash 0.189, Grok 3.443, MiMo-Pro 0.173, Gemini 3.8 Flash 0.867, Muse 0.629, DeepSeek 0.169, Qwen3.8 Max 1.624, Luna 0.103, MiMo-Flash 0.071, Haiku 0.146, Kimi K3 1.360, GLM-5.3 1.276, GLM-5.4 0.996, M4 0.665.
- **Not applied / noted only:** Terminal-Bench 2.1 re-measure ×7 is an unused saturated anchor (Step 5), values left frozen; tau2 DeepSeek V4 Pro 96.2 re-confirmed on the eval page (model-page row n/p); DeepSeek 1214 still has no AA/Vals/Arena row (AA 404, unchanged from iteration-57); every DeepSeek figure stays labelled 1017.

### 35.3 Arena Agent cost p50 — whole `tasks/mo` column refreshed (all 23 rows, one 12 Dec snapshot)

Before/after `cost p50` (USD) → `tasks/mo` (share): MiMo-V2.6-Pro 0.19→0.17, 79→88 (1.14%, B); GLM-5.3 1.29→1.28, 155→156 (0.64%, B); Kimi K3 1.60→1.36, 9→11 (9.09%, P); Grok 4.7 3.44→3.44, 4→4 (25%, P); Muse Spark 1.3 Contributor 0.58→0.63, 103→95 (1.05%, N); GLM-5.3-Flash 0.22→0.19, 273→316 (0.32%, B); MiMo-V2.6-Flash 0.08→0.07, 750→857 (0.12%, B); DeepSeek V4.1 Flash 0.17→0.17, 588→588 (0.17%, B); GPT 6 Luna 0.11→0.10, 136→150 (0.67%, N); Qwen3.8 Flash n/p→n/p, n/p→n/p (—); Qwen3.8 Max 1.45→1.62, 10→9 (11.11%, P); DeepSeek V4 Pro n/p→n/p, n/p→n/p (D); MiniMax M3 0.80→0.39, 75→154 (0.65%, D); Kimi K2.7 Code n/p→n/p, n/p→n/p (D); Qwen3.7 Plus 0.17→0.18, 353→333 (0.30%, D); Claude Haiku 5.5 0.15→0.15, 100→100 (1.00%, D); Gemini 4 Argon 1.35→1.23, 11→12 (8.33%, G); Gemini 3.8 Flash 0.93→0.87, n/p→n/p (D); Kimi K3.1 Pro n/p→1.51, n/p→40 (2.50%, P); Hy4 0.40→0.57, 150→105 (0.95%, B); Qwen4 Max 0.51→1.91, 29→8 (12.50%, P); GLM-5.4 n/p→1.00, n/p→15 (6.67%, P); MiniMax M4 n/p→0.67, n/p→22 (4.55%, P). No tier changed; Kimi K3.1 Pro resolves to P at 2.5% (just above the 2% ceiling); GLM-5.4 15 and MiniMax M4 22 stay P; Hy4 stays B.

### 35.4 Second anchors — D5 per-cell coverage and wiring

- **ARC-AGI-2 (deep-reasoning):** all four CF1 cells have 3/3 candidates at their router rungs — `D=2`: Claude Sonnet `high` 67.36, Antigravity Hydrogen `high` 90.0, OpenCode DeepSeek `max` 78.06; `D=3`: Claude Opus `xhigh` 92.50, Antigravity Neon `xhigh` 93.75, OpenCode DeepSeek `max` 78.06 → **wired for the four `deep-reasoning` cells only** (`EXTRA["deep-reasoning"] = ["ARC-AGI-2"]`).
- **Arena Agent:** rung coverage (candidates with a row at their router rung): `agentic-code` D=2 1/3 (OC), D=3 2/3 (AG+OC); `terminal-tool` D=2 0/3, D=3 1/3 (AG); `workflow-automation` D=2 0/3, D=3 1/3 (AG); `deep-reasoning` D=2 2/3 (CL Sonnet High + OC DeepSeek Max), D=3 2/3 (AG Neon xHigh + OC DeepSeek Max). Its score is the signed net-outcome fraction (negative values), not a ratio scale, and Rule VR1 excludes Arena Agent from `perf`; it stays non-decisive for CF1 (like official TB 4.1), recorded only in `external.arena_agent_2026_12_12` with rung labels as written. Vals TB-Science, Zapier and official TB 4.1 stay as in iteration-50.

### 35.5 Re-derived pairs, badge cells and goldens

**VR1 pairs changed (old → new), by cause:**
- **D3 cost refresh only:** `deep-reasoning` right base `Hy4 · DeepSeek V4.1 Flash → DeepSeek V4.1 Flash · Hy4` (DeepSeek perf 0.707 E 1.768; Hy4 perf 1.000 E 1.500→1.050), NC1 `Hy4 · GPT 6 Luna → DeepSeek V4.1 Flash · GPT 6 Luna`; `science` right base and NC1 `Hy4 · DeepSeek V4.1 Flash → DeepSeek V4.1 Flash · Hy4` (Hy4 E 1.500→1.050); `doc-data-understanding` right NC1 `DeepSeek V4.1 Flash · MiMo-V2.6-Flash → GPT 6 Luna · MiMo-V2.6-Flash` (Luna E 1.255→1.384).
- **D1/D2 values only (incl. ARC anchor rows):** `knowledge-work` right base `DeepSeek V4.1 Flash · MiMo-V2.6-Flash → DeepSeek V4.1 Flash · GLM-5.3` (GLM perf 0.783→0.768 E 1.214→1.199; MiMo-Flash perf 0.708→0.710 E 1.771→1.775); `long-context` left base+NC1 `GLM-5.3-Flash · DeepSeek V4.1 Flash → DeepSeek V4.1 Flash · GLM-5.3-Flash` (DeepSeek perf 0.958→0.886 E 2.396→2.215; GLM-Flash perf 0.963→0.642 E 2.409→1.605); `long-context` right base `GLM-5.3-Flash · DeepSeek V4.1 Flash → DeepSeek V4.1 Flash · Hy4` (Hy4 new row perf 1.000 E 1.050); right NC1 additionally D3: `→ DeepSeek V4.1 Flash · GPT 6 Luna` (Luna perf 0.640→0.880 E 0.871→1.321); `deep-reasoning` right NC1 D1/D2 alone `Hy4 · GPT 6 Luna → Hy4 · DeepSeek V4.1 Flash` (DeepSeek ARC row perf 0.707→0.805 E 1.768→2.012), final after D3 `→ DeepSeek V4.1 Flash · GPT 6 Luna` (Luna perf 0.760 E 1.140; Hy4 E 1.050).

**Badge cells changed (perf C/A/O, old → new), by cause:**
- **D3 cost refresh only:** `deep-reasoning` D=3 R≤2 `AG = › CL › OC` (0.949/0.948/0.518, OC Hy4) → `AG = › CL › OC` (0.949/0.948/0.363, OC DeepSeek max); D=3 R=3 same perf 0.949/0.948/0.518→0.363; D=2 R=3 `AG › CL † › OC` (0.727/1.0/0.615) → `AG › CL › OC` (0.727/1.0/0.434); `science` D=3 R≤2 and R=3 `0.927/0.965/0.407 → 0.927/0.965/0.303` (OC Hy4→DeepSeek max, order unchanged); D=2 R=3 `0.761/1.0/0.514 → 0.761/1.0/0.393`.
- **D1/D2 values only:** `knowledge-work` all four base cells perf C/A/O `0.747/0.623/0.912 → 0.746/0.638/0.918` (D=2) and `0.999/0.894/0.781 → 0.999/0.892/0.786` (D=3), orders unchanged; `long-context` all four base cells OC GLM-5.3-Flash → DeepSeek V4.1 Flash: D=2 R≤2 `OC = › AG = › CL` 0.37/0.532/1.0 → 0.695/1.0/0.982; D=3 R≤2 `OC = › AG = › CL` 0.403/0.62/1.0 → 0.65/1.0/0.842; D=2 R=3 `OC † › AG † › CL → OC = › AG † › CL` 0.695/1.0/0.982; D=3 R=3 `OC † › AG † › CL → AG † › OC † › CL` 0.65/1.0/0.842.
- **D5 ARC wiring (after D3):** `deep-reasoning` D=2 R≤2 `AG › CL › OC` 0.727/1.0/0.434 → `AG › OC = › CL` 0.734/1.0/0.578; D=2 R=3 `AG › CL † › OC` 0.727/1.0/0.615 → `AG › OC = › CL` 0.734/1.0/0.578; D=3 R≤2 and R=3 `AG = › CL › OC` 0.949/0.948/0.363 → 0.961/0.965/0.519 (order unchanged); NC1 D=2 R=3 `AG † › OC † › CL` 0.717/0.984/0.927 → `OC = › AG › CL` 0.724/0.985/0.951; NC1 D=3 R≤2/R=3 `AG = › CL › OC` 0.949/0.948/0.787 → 0.961/0.965/0.849.
- **Final base cells whose order changed:** `deep-reasoning` D=2 R≤2 `AG › CL › OC → AG › OC = › CL`; D=2 R=3 `AG › CL † › OC → AG › OC = › CL`; `long-context` D=2 R=3 `OC † › AG † › CL → OC = › AG † › CL`; D=3 R=3 `OC † › AG † › CL → AG † › OC † › CL`; NC1 `deep-reasoning` D=2 R=3 `AG † › OC † › CL → OC = › AG › CL`.

**Goldens:** 22 of 84 changed through `derive_goldens.py` (`c2, d1, g1, t1, sc1, sc2, dr1, da1, dg1, kw1, v1, w2, ag3, ag5, ag3tr, lc1, lc1tr, lim1, lim1tr, kw2, kw2tr, sub1r3`); cold-run list in `evals/routing/results/iteration-59/coldrun-list.md` (batches of 8). `Cold run: Sonnet 5.5 pending (batched at the user's request).`

### 35.6 Tier-P notes, not-rated builds, AG2 text correction

- **D6:** GLM-5.4 and MiniMax M4 notes drop the "no Arena row" caveat; both pool rows now carry Vals TB 4.0 41.92 / 44.95 and Arena 0.54 ±2.76 @ USD 1.00 / 8.51 ±2.96 @ USD 0.67 (12 Dec); never emitted, tier P. (`§29.3` remains the historical pre-iteration-46 snapshot.)
- **D7 — not rated (no pool change):** DeepSeek V4.1 Flash 1214 still unmeasured (AA 404; all rows 1017); Hy4 Flash (new Go/models.dev id, Vals TB 4.0 15.15, official TB 11.82, no rung); Muse Ember 1.1 (AA II 40.8 max, Vals TB 4.0 45.96, Arena 1.68; free `muse-ember-1.1-free`); GPT-6.3 Astra (AA II 64.0, Vals TB 4.0 #1 68.69, Arena 28.4, Zapier XHigh 45, ARC 95.8; a rival, never a router row); longcat-2.5 (Go 11,400/5 h), step-5-preview (deprecated), iceman-contributor-free (limited time), free ids crouton/space-bunny/hungerg/beam-free on models.dev; console row count 30, `step-5` cap cell reads "Limited time".
- **D8:** the AG2 class-equivalence sentence in `SKILL.md`, `claude-ai/instructions.tr.md`, `routing_policy.json` and §30.3 now quotes the evidence values — Hydrogen `xhigh` 54.1 (`high` 51.0) ~ Sonnet 5.5 `xhigh` 49.9; Carbon `high` 60.1 and Neon `xhigh` 61.5 ~ Opus 5.5 `xhigh` 57.5; no rule meaning and no cell changed. `SKILL.md` grew 78,225 → 78,404 B (ceiling 79,000).

---

## 36. Iteration-62 — prompt-training-only gate (16 December 2026)

Prompt-storage duration gates are removed from the router everywhere (policy only; no benchmark numbers changed). The privacy gate in Step 1 and Rule NC1 now screens **only models that train on prompts** (`Muse Spark 1.3 Contributor` and training-enabled Contributor/Free endpoints); Antigravity's `AG-OPT` / `AG1` Google data-use note is untouched.

### 36.1 What becomes default for everyone

- **Gemini 4 Argon (Rule GM1 + Rule A1-OC):** `#1` at `high` on the six GM1 rows in the right-hand column (`D = 3` or `R = 3`) for everyone, never taking a slot at `D ≤ 2` with `R ≤ 2`, and `#2` after a stated shortfall on a GM1 row at `D = 2`. Shared-allowance cost: USD 15 cap, ~12 tasks/month at Arena p50 USD 1.23 (~8.3% of the allowance per task), named on the auto-added Gemini line (Step 7 rule 11). The separate NC1 Argon badge table is merged into Step 6's single badge table.
- **GPT 6 Luna:** moves from NC1-only to Tier B routable (`cap USD 15`, `150 tasks/month`, `share 0.67%`). Takes `#2` at `low` on `latency-volume` and enters four Step 4-OC right-column pairs via VR1 (`deep-reasoning`, `long-context`, `research-synthesis` at `#2`, and `doc-data-understanding` at `#1` when not overlaid by GM1).
- **Grok 4.7 and Claude Haiku 5.5:** no longer eliminated at Step 1; VR1's share ceiling (`Grok 4.7`: 4 tasks/mo, tier P) and Rule E9 (`Haiku 5.5`: cap pressure on Go) still keep them out of OpenCode pairs.
- **Step 7 rules 9/10/11:** rule 9 drops the non-confidential duration list and carries only the prompt-training note when NC1 fires; rule 10 drops DeepSeek's monthly renewal clause (keeping peak hours 2×); rule 11 carries only Argon's cap/allowance note.

---

## 37. Iteration-63 — Go 16 Dec data refresh and Muse Ember 1.1 (16 December 2026)

Live plain GETs read 2026-12-16 (`opencode.ai/console/go`, `opencode.ai/zen/go/v1/models`, `opencode.ai/zen/v1/models`, `opencode.ai/docs/go/`, `opencode.ai/docs/zen/`, `models.dev/api.json`, Artificial Analysis model pages + changelog, Arena Agent HF dataset `lmarena-ai/leaderboard-dataset`, Vals TB 4.0 / 4.1 / Science, ARC Prize, Zapier top-10, official `terminal-bench.ai`).

### 37.1 Muse Ember 1.1 — added as rated row 24 (VR1 Tier B)

- **Go console & catalogue (`muse-ember-1.1`, Meta, `New`, `Limited regions`):** Go cap **USD 60** (41,200 est. reqs / 5 h; Go Plus USD 240 / 165,000; Teams USD 65), USD 0.07 / 0.35 per 1M, cache read USD 0.002, 1,048,576 context / 270,000 output, text+image+video+pdf, efforts `minimal | low | medium | high | xhigh | max`, `training: false`. Region-limited by Meta's Geographic Use Policy.
- **Artificial Analysis (`https://artificialanalysis.ai/models/muse-ember-1-1`, `Max`, rel 2026-12-08, v5.0.2, read 2026-12-16):** II **40.8** (`40.76`) at **USD 0.0773/task**, 159.5 tok/s, TTFT **22.5 s** (not sub-second, so `latency-volume` stays DeepSeek · GPT 6 Luna); TB 4.0 `n/p`, TB 4.1 **54.0%**, FrontierCode-AA 2.0 **29.7%**, HLE-Diamond **29.0%**, CritPt v2 Hard **46.5%**, TB-Science **27.1%**, Omniscience v1.1 **6.8** / accuracy **25.0%** / hallucination **24.2%**, AutomationBench-AA **71.6%**, AA-Briefcase **1568.3** `[1558.01, 1578.91]`, MLCR-AA **22.8%**, GDP.pdf **27.4%**; GDPval-AA / AA-LCR / MMMU-Pro / tau2 / tau3 / ITBench / EnterpriseOps / Harvey / AnalystAgent `n/p`.
- **Vals & official TB:** Vals TB 4.0 **45.96%** @ USD 0.12 (`Updated 12/9/2026`); Vals TB 4.1 **44.95%**; official `terminal-bench.ai` TB 4.1 **47.27%** (`xhigh`, n=330).
- **Arena Agent HF (`2026-12-15`, 9,434 sessions):** **+1.81% ±3.08**, `cost_per_task_p50 = USD 0.0300` → **2,000 tasks/month** (`share 0.05%`, `share_eff 0.40%`) → **VR1 Tier B pair-eligible**.
- **VR1 placement (19 of 20 cells + `D ≤ 1`):** `#1` on `D ≤ 1`, `agentic-code` L/R, `deep-reasoning` L/R, `research-synthesis` L/R, `science` L/R, `other` L/R (under GM1 Argon `#1` on the right-hand column of the 6 GM1 rows); `#2` on `terminal-tool` L/R (1 of 2 anchors), `knowledge-work` L/R, `workflow-automation` L/R, `long-context` L, `doc-data-understanding` L/R. Only `long-context` R (`DeepSeek · GPT 6 Luna`) and `latency-volume` (`DeepSeek · GPT 6 Luna`) stay unchanged.
- **CF1 badge table (4 runner-up/mark changes, 0 first-arm flips):** `agentic-code` `D=2 R≤2` `AG = › CL › OC` → `AG = › OC = › CL` (without Claude: single-anchor tie on FC 2.0 → `OC`); `deep-reasoning` `D=2 R≤2` `AG › OC = › CL` → `AG › CL › OC`; `other` `D=2 R=3` `AG † › CL † › OC` → `AG † › OC = › CL`; `other` `D=3 R≤2` `AG = › CL = › OC` → `AG = › OC = › CL`.

### 37.2 DeepSeek V4.1 Flash 1214 Free twin & new never-selected IDs

- **DeepSeek free twin:** Go console (`DeepSeek V4.1 Flash 1214`, `New`) and Zen's free twin `opencode/deepseek-v4.1-flash-free` (`DeepSeek V4.1 Flash 1214 Free`, canonical `deepseek/deepseek-v4.1-flash-1214`, USD 0/0, **200k context / 32k output**, verified live 2026-12-16 on `/zen/v1/models` and `models.dev`) now both serve the **1214** build. Figures stay labelled **1017** (`measured_revision`) until AA/Vals/Arena publish full 1214 coverage (see §37.4).
- **Recorded as never selected:** `deepseek-v4.1-flash-fast` (`DeepSeek V4.1 Flash 1214 Fast`, Go `/v1/models` only, cap USD 20, USD 0.30/1.20, 1M/384k, peak 2×, no separate AA/Arena row) and `gemini-decision-2` (`Gemini Decision 2`, Go + Zen, `type: decision`, cap USD 10, 262k ctx, non-chat multimodal calibrated-probability decision model).

### 37.3 16 Dec number diffs applied

- **AA (`v5.0.2`, 527 rung-matched checks):** 505 unchanged, **21 applied** (16 small AA-Briefcase Elo drifts ±0.20–0.81 across pool/Claude/Antigravity + 95% CIs; `Gemini 3.8 Flash` Tier D HLE-Diamond `47.8 → 33.1`, CritPt v2 `18.3 → 46.5`, HLE `48.0 → 47.8`, CritPt `18.0 → 18.3`; `Claude Haiku 5.5` Tier D `anchors.MLCR-AA` `15.0 → 35.0`), 1 `n/p_live` (`DeepSeek V4 Pro` tau2 96.2 confirmed on `evaluations/tau2-bench`).
- **Arena Agent HF (`2026-12-15`, 77 rows):** refreshed scores & `cost_per_task_p50_usd` for all rated models (`GLM-5.3` 156→159, `Muse Spark 1.3` 95→100, `MiniMax M3` 154→140, `Claude Haiku 5.5` 100→107, `MiniMax M4` 22→23 tasks/mo; zero VR1 tier flips). `arena.ai/leaderboard/agent` web UI returns HTTP 403 (screenshot needed).

### 37.4 Proposed, not applied (STOP-RULE)

- **DeepSeek V4.1 Flash 1214 AA/Vals numbers:** `/models/deepseek-v4-1-flash-1214` is HTTP 404, but AA published `DeepSeek V4.1 Flash 1214 (Max)` at `/models/deepseek-v4-1-flash` (`rel 2026-12-14`, v5.0.2: II `40.64` @ USD 0.8575/task, 230 tok/s, TB 4.1 `53.0%`, FC 2.0 `28.4%`, HLE-D `33.1%`, CritPt2 `42.0%`, TB-Sci `30.5%`, Omni `-0.5` / `38.8%` / `64.2%`, AutoB `73.4%`, Briefcase `1635.82` `[1625.16, 1646.74]`, MLCR `32.2%`, GDP.pdf `22.8%`) and Vals TB 4.1 added `44.95%` @ USD 0.68. Missing AA TB 4.0, Vals TB 4.0, Arena Agent 1214 `cost_p50`, GDPval-AA, AA-LCR, MMMU-Pro, ARC-AGI-2 → kept `measured_revision: "1017"`.
- **`opencode/muse-ember-1.1-free` on Zen:** `canonical_id: meta/muse-ember-1.1`, 1M/270k, free, `docs/zen/`: not used for model training (removed from `/go/v1/models`). Adding a Step 7 free-twin auto-line requires a new rule → proposed, not applied.
- **`Step 5`** (`step-5`, USD 60 cap): AA II `40.4`, TB 4.1 `44.4%`, HLE-D `43.5%`, CritPt2 `47.0%`, Omni `+32.1` / `50.1%` / `36.1%`; Arena/Vals only test `Step 5 Preview` (`2026-09-16`) → no verified `tasks_per_month`, stays unrated.
- **`Hy4 flash`** (AA II `24.3`, TB 4.0 `17.2%`, Omni hall `92.4%`, new Arena 15 Dec `-4.44%` @ USD 0.0269 → 3,718 tasks/mo) & **`MiniMax M3.1 Flash`** (AA II `29.1`, TB 4.0 `25.8%`, Omni hall `93.7%`, Arena `-5.52%` @ USD 0.2625 → 76 tasks/mo): strictly dominated Tier D models already in `NEVER_ON_LINE`; left outside the 24-model pool.
- **`muse-spark-1.2-contributor` & `muse-spark-1.3-contributor`:** absent from `/go/v1/models` on 2026-12-16 while still listed on `console/go` and `docs/go/`; keep `Muse Spark 1.3 Contributor` in pool until removed from console.
- **Unratable unchanged:** `Qwen3.8 Flash` (AA only tests `Qwen3.8-Flash-Next` 256k), `LongCat-2.5` (AA 404), `GPT-5.6 Luna` (no Arena), `Beam Contributor` (trains, no Arena cost), `SubQ Savant 1.4 Free` (`Limited regions` badge added), `Iceman Contributor Free`.

---

## 38. Iteration-64 — DeepSeek 1214 partial refresh, Ember region & Zen free twin (17 December 2026)

Live plain GETs read 2026-12-17 (`artificialanalysis.ai/models/deepseek-v4-1-flash`, `/models/deepseek-v4-1-flash-1017`, AA eval pages, `vals.ai/benchmarks/terminal-bench-{4,4-1,science}`, HF `lmarena-ai/leaderboard-dataset`, `arcprize.org/leaderboard`, `zapier.com/benchmarks`, `terminal-bench.ai/`, `models.dev/api.json`, `opencode.ai/console/go`, `opencode.ai/zen/v1/models`, `opencode.ai/zen/go/v1/models`, `opencode.ai/docs/zen`).

### 38.1 DeepSeek V4.1 Flash 1214 anchors vs 1017 fallbacks

- **1214 applied (AA `/models/deepseek-v4-1-flash`, HTTP 200, `Max`, rel `2026-12-14`):** Intelligence Index v5.0.2 **40.6** (`40.642`, displayed `41`) @ **USD 0.8575** AA list price (`0.30/1.20` per 1M, **not** Go's `0.15/0.60`), **208k** output tokens/task (vs 139k on 1017), **229.6 tok/s** (`230`), TTFT **0.81 s**, first answer token **27.39 s**; TB 4.1 **53.0%**, FrontierCode-AA 2.0 **28.4%**, HLE-Diamond **33.1%**, CritPt v2 Hard **42.0%**, TB-Science 0.1 **30.5%**, Omniscience v1.1 **−0.5** / accuracy **38.8%** (`38.77%`) / hallucination **64.2%** (`64.18%`), AutomationBench-AA **73.4%**, AA-Briefcase **1635.82** `[1625.16, 1646.74]`, MLCR-AA **32.2%**, GDP.pdf **22.8%**. External 1214 rows: Vals TB 4.1 **44.95%** @ USD 0.68 (`Updated 12/14/2026`, kept separate from TB 4.0); official `terminal-bench.ai` TB 4.1 **57.0% ± 3.6%** (`56.97%`, `max`, `n=330`, Claude Code).
- **1017 fallback (nearest same-family measurement; no 1214 row on 2026-12-17):** AA TB 4.0 **33.8%**, Vals TB 4.0 **31.82%** (`Updated 12/9/2026`), Arena Agent HF (`2026-12-15`) **−0.44%** @ **USD 0.1661** p50 (`588 tasks/mo`), ARC-AGI-2 **78.06%**, GDPval-AA **1745.77** `[1724.98, 1766.56]`, AA-LCR **82.7%**, MMMU-Pro **80.6%**, AA-SciCode **55.9%**, AA-HLE **43.3%**, CritPt **24.0%**, Zapier 1.5.3 pass^5 **14%**.
- **Arena `tasks/mo` sensitivity (`share_eff = 0.40` while `tasks/mo >= 250`, i.e. `p50 <= USD 0.40`):** at 1017 p50 `USD 0.1661` (`0.17` rounded) → `588 tasks/mo` (`share 0.17%`). Because 1214 outputs ~50% more tokens (208k vs 139k = `1.496x`), at **+50%** (`USD 0.249` / `0.255`) → `~392–402 tasks/mo` (`share 0.25%`) and even at **+100%** (`USD 0.332` / `0.34`) → `~294–301 tasks/mo` (`share 0.33–0.34%`): **neither crosses `USD 0.40`**, so `share_eff = 0.40` holds.
- **Factual-recall gate:** kept — DeepSeek 1214 hallucinates **64.2%** at `max` (vs GLM-5.3-Flash 38.3%, Ember 24.2%; Hy4 89.1%).
- **Derived movements:** **7 VR1 base pairs** (`deep-reasoning` L/R, `science` L/R `Ember · DeepSeek` / `Ember · Hy4` → `DeepSeek · Ember`; `workflow-automation` L/R `GLM-5.3-Flash · Ember` → `GLM-5.3-Flash · DeepSeek`; `doc-data-understanding` R `GPT 6 Luna · Ember` → `DeepSeek · Ember`); **4 CF1 badge cells** changed order/mark (`long-context` D=3 R=3 first-arm flip `AG † › OC † › CL` → `OC = › AG † › CL`; `long-context` D=2 R=3 `OC =` → `OC †`; `knowledge-work` D=2 R=3 `OC =` → `OC †`; `deep-reasoning` D=2 R≤2 `AG › CL › OC` → `AG › OC = › CL`); **21 goldens** changed pair/tie/low (`c2, d1, g1, j1, m1, n1, t1, sc1, dr1, da1, dg1, kw1, v1, fa1, ag5, ag8, ag3tr, lim1, lim1tr, sub3, em1`).

### 38.2 Muse Ember 1.1 region (`works`) & Zen free twin (`Step 7 rule 16`)

- **Region:** verified working (`EMBER_REGION = works`); removed `"availability in Türkiye unverified"` everywhere while keeping `"Region-limited by Meta's Geographic Use Policy"`.
- **Zen free twin (`opencode/muse-ember-1.1-free`):** verified live 2026-12-17 on `https://opencode.ai/zen/v1/models`, `https://models.dev/api.json` (`canonical_model_id: meta/muse-ember-1.1`, `1,048,576` context / `270,000` output, USD 0/0) and `https://opencode.ai/docs/zen` (`Not used for model training. Data is retained for 30 days`). Added as Step 7 rule 16 (`FR1`, `grade_routing.py ALLOWED_PREFIXES`, `derive_goldens.py`, `instructions.tr.md`, and 35 additional Ember auto-line goldens).

---

## 39. Iteration-65 — Data refresh, 60% factual-recall gate, Step 5 & Hy4 flash rated, AG2 higher-perf tie-break (17 December 2026)

Live plain GETs read 2026-12-17 (`opencode.ai/console/go`, `/zen/go/v1/models` [37 ids], `/zen/v1/models` [12 free ids], `/docs/console/go/`, `/docs/console/models/`, `models.dev/api.json`, `ai.google.dev/gemini-api/docs/deprecations` + `/changelog`, `artificialanalysis.ai/models/{step-5,tencent-hy4-flash,deepseek-v4-1-flash,gpt-6-luna,minimax-m3-1-flash,mimo-v2-6-pro,mimo-v2-6-flash,kimi-k3-1-pro,qwen4-max,minimax-m4,glm-5-4,gemini-4-{hydrogen,neon,carbon},claude-{sonnet-5-5,opus-5-5,fable-5-2}}`, `artificialanalysis.ai/evaluations/terminalbench-4-0`, `vals.ai/benchmarks/terminal-bench-{4,4-1}`). Arena figures are labelled *Arena, Gemini-transcribed* with their dates.

### 39.1 D1 — Factual-recall gate (`> 60%` AA-Omniscience v1.1 hallucination)

- Replaced the hard-coded `["DeepSeek V4.1 Flash", "Hy4"]` list in `derive_opencode_rows.py` with a threshold over `AA-Omniscience v1.1 hallucination rate (lower better)`: any model > 60% at the emitted rung (using the nearest published rung of the same model where the emitted rung is unpublished — so DeepSeek V4.1 Flash at `low` stays gated by its `high` `61.2%` / `max` `64.2%`) is removed from `research-synthesis`. One Omniscience version per comparison: GPT 6 Luna's v1 `76.7%` is replaced by v1.1 `79.35%` (`Max`, confirmed on `/models/gpt-6-luna`).
- **Gated pool models (5):** `Hy4 flash` (`high` **92.39%**), `Hy4` (`high` **89.07%**), `GPT 6 Luna` (`max` **79.35%**; `low` 84.82%), `DeepSeek V4.1 Flash` (`1214 max` **64.18%**, `1017 high` **61.2%**), and `MiMo-V2.6-Pro` (`default` **60.22%**, confirmed `0.602249` on `/models/mimo-v2-6-pro`). (Tier D dominated models `DeepSeek V4 Pro` 94.1% and `MiniMax M3` 91.4% also exceed 60% on AA, never emitted; `MiniMax M4` emits `max` `41.61%` <= 60%, `xhigh`/`medium`/`low` 60.78%/60.77%/66.87% never emitted.)
- **Derived pair move (1):** `research-synthesis` right (`D = 3` / `R = 3`) moves `Muse Ember 1.1 · GPT 6 Luna` → **`Muse Ember 1.1 · GLM-5.3`** (with GM1 Argon `#1`, Ember stays `#2`).

### 39.2 D2 & D3 — Step 5 (proxy) and Hy4 flash join the 26-model pool (Tier B, 0 pairs / 0 badges)

- **Step 5 (`step-5`, row 25, Tier B promo):** Go cap **USD 60** / Go Plus **USD 180** / Teams **USD 65**, `1,700` / `5,110` req per 5 h, tagged *"New, Limited time"* with console banner *"Step 5 gets higher usage limits for a limited time"* (no base cap shown); `/zen/go/v1/models` efforts `low|medium|high|xhigh|max`; privacy `0 days`, not trained on. AA v5.0.2 (`/models/step-5`): II **40.4** @ **USD 1.48/task** (replaces stale 2.53), FC 2.0 **25.1%**, HLE-D **43.5%**, CritPt2 **47.0%**, Briefcase **1475.46**, AutoB **65.5%**, MLCR **32.8%**, GDP.pdf **17.8%**, TB-Sci **22.9%**, MMMU-Pro **76.0%**, Omni v1.1 **32.1 / 50.1% / 36.1%**, TB 4.1 **44.4%** (not an anchor), TB 4.0 `n/p`. Vals TB 4.0 (**conflict**): Gemini claimed `38.89 ±5.02`, plain GET of `vals.ai/benchmarks/terminal-bench-4` shows proxy `Step 5 Preview` at **31.82%** (stderr 4.58). Arena *"Step 5 Preview"* (12 Dec, Gemini-transcribed): Elo `1,042 ±20`, `13,104` sessions, p50 **USD 0.79** (proxy) → `76 tasks/mo` (`share 1.32%`). Added Step 5 cap watch to `scripts/revision_watch.py`. Reached **0** OpenCode pairs and **0** badge cells.
- **Hy4 flash (`hy4-flash`, row 26, Tier B):** Go cap **USD 100** / Go Plus **USD 200** / Teams **USD 105**, `60,700` / `121,000` req per 5 h; `/zen/go/v1/models` efforts `none|high`; privacy `0 days`, not trained on. AA v5.0.2 (`/models/tencent-hy4-flash`): II **24.3** @ **USD 0.0562/task**, `124.2` tok/s, FC 2.0 **20.0%**, HLE-D **17.9%**, CritPt2 **31.0%**, Briefcase **1324.52**, AutoB **61.0%**, GDP.pdf **17.8%**, TB-Sci **4.3%**, Omni v1.1 **−24.7 / 35.2% / 92.39%** (> 60% gated), TB 4.1 **17.2%** (**conflict**: absent from `/evaluations/terminalbench-4-0`, so AA TB 4.0 stays `n/p`). Vals TB 4.0 **15.15%** (stderr 3.31). Arena (12 Dec, Gemini-transcribed): Elo `1,055 ±16`, `11,802` sessions, p50 **USD 0.03** → `3,333 tasks/mo` (`share 0.03%`). Reached **0** OpenCode pairs and **0** badge cells.

### 39.3 D4–D8 & cross-checks

- **D4 AG2 tie-break:** at `D = 3`, higher perf wins inside the 1.05 band (dropped cheapest-list-price rule). **4 Antigravity cells** move `Neon xhigh` → **`Carbon high`**: `terminal-tool` (1.000 vs 0.975), `deep-reasoning` (0.985 vs 0.938), `science` (0.965 vs 0.959), `doc-data-understanding` (1.000 vs 0.986). **0 badge cells** move; **20 goldens** updated (`c2, d1, g1, j1, k1, k2, t1, sc1, dr1, da1, dg1, v1, fa1, ag5, ag8, ag3tr, lim1, lim1tr, np2, sub3`).
- **DeepSeek 1214 & Luna & Hydrogen Briefcase:** DeepSeek 1214 Arena 15 Dec (Max, Gemini-transcribed: Elo `1,152 ±27`, `4,931` sessions, `5.9` min, p50 **USD 0.15**, net-outcome `n/p` so `-0.44%` stays 1017 fallback) updates `588 → 667 tasks/mo` (`share_eff` stays `0.40%`); AA TB 4.0 (`33.8`) and Vals TB 4.0 (`31.82`, updated 2026-12-09) remain 1017 fallbacks. GPT 6 Luna AA v5 cost updated `0.15 → 0.20/task` (`0.2038`). Gemini 4 Hydrogen `high` Briefcase updated `1495.93 → 1495.86 [1486.02, 1505.59]`.
- **D5 Argon caveat, D6 Free lane (Rule 15 withdrawn), D7 Muse Spark note, D8 E1 check:** see §13 for Argon & free-lane details. Muse Spark 1.3 Contributor stays Tier N (Meta API/PAYG removed 16 Dec [Gemini]; Go console lists it, `/zen/go/v1/models` lacks it → Go availability unverified). Claude cross-check: all stored AA v5 values match plain GETs (Opus 5.5 `xhigh` MLCR `25.0%` & Omni hall `65.0%` confirmed on `/models/claude-opus-5-5`); E1 `Sonnet 5.5 max` vs `Opus 5.5 xhigh` on v5: Index `54.7` vs `57.5`, TB 4.0 `63.6` vs `59.6`, FC 2.0 `41.9` vs `44.2`, HLE-D `53.3` vs `64.0`, CritPt2 `59.0` vs `67.5`, AutoB `71.8` vs `65.0`, MLCR `41.7` vs `25.0`, Briefcase `1804` vs `1753`, Omni hall `43.3` vs `65.0`, cost `$10.02` vs `$6.05` (E1 unchanged).

## 40. Iteration-67 — OpenCode Free fifth line (Rule FR2, 17 December 2026)

### 40.1 Candidate universe, limits and unverified fields

Only the two proven no-training Zen free twins enter Rule FR2:

| Display name (`OpenCode Free:` line) | Zen model id | Paid twin | Context / output | Training policy | Effort rungs (`D ≤ 1` / `D ≥ 2`) | Modality & endpoint verification |
|---|---|---|---|---|---|---|
| **DeepSeek V4.1 Flash 1214 Free** | `opencode/deepseek-v4.1-flash-free` | `DeepSeek V4.1 Flash` (1214 build) | **200k / 32k** | Not trained on (`opencode.ai/docs/zen`) | `low` / `max` *(free-twin variants unverified — assumed equal to paid Go twin)* | Paid twin: text + image, 230 tok/s (AA 1214); **free-twin image input & TTFT/throughput unverified** (treated as paid twin) |
| **Muse Ember 1.1 Free** | `opencode/muse-ember-1.1-free` | `Muse Ember 1.1` | **1,048,576 / 270,000** (1M / 270k) | Not trained on (`opencode.ai/docs/zen`) | `low` / `max` *(free-twin variants unverified — assumed equal to paid Go twin)* | Paid twin: text + image + video + pdf, TTFT 22.5 s; **free-twin image input & TTFT unverified** (treated as paid twin) |

- **Excluded free models (never candidates):** `opencode/mimo-v2.6-flash-free` (docs say "collect feedback" without a no-training guarantee; Step 7 Rule 15 withdrawn), `opencode/hy4-flash-free` (Omniscience v1.1 hallucination 92.39% > 60% gated, and never ahead of the two proven twins on perf), and every other free endpoint listed in §13 / §37 / §39 (unmeasured, trains on prompts, NVIDIA trial terms, or decision endpoint).
- **Eliminations (FR2 b):** factual recall (>60% Omniscience v1.1 hallucination) removes DeepSeek Free (64.2%) and keeps Ember Free (24.2%); stated or known context >200k tokens (~500+ pages) removes DeepSeek Free (200k window) and keeps Ember Free (1M); sub-second latency / high-volume bulk removes Ember Free (22.5 s TTFT) and keeps DeepSeek Free; deciding Step 1 gates (`offensive`, `biology`, `computer-use`, `TG1`) print `OpenCode Free: use Claude — same gate`. If both twins are eliminated (e.g. sub-second latency with >200k context), the line prints `OpenCode Free: none usable — <reason, ≤ 12 words>`.

### 40.2 Derived free picks per capability row (`scripts/derive_opencode_rows.py`)

`fr2_pick(data, policy, row, column)` uses VR1's `perf`, column eligibility floor (`F = 50%` left / `70%` right), leader coverage (`min(N_row, 2)`) and tie band (`K = 1.5`) with share ignored (zero allowance); ties break to wider limits (`Muse Ember 1.1 Free`, 1M / 270k vs 200k / 32k).

| Capability row | Left (`D ≤ 2, R ≤ 2`) | Right (`D = 3` or `R = 3`) | Basis |
|---|---|---|---|
| `D ≤ 1` (any non-bulk tag) | **Muse Ember 1.1 Free** (`low`) | same | Index v5.0.2: Ember 40.8 vs DeepSeek 40.6 (tie < 1.5 → Ember) |
| `agentic-code` | **Muse Ember 1.1 Free** (`max`) | same | Ember 97.6% vs DeepSeek 80.3% (both ≥ 2/6 coverage) |
| `terminal-tool` | **DeepSeek V4.1 Flash 1214 Free** (`max`) | same | DeepSeek 2/2 coverage (`AA TB 4.0` + `Vals TB 4.0`) vs Ember 1/2 (`AA TB 4.0` n/p) |
| `deep-reasoning` | **Muse Ember 1.1 Free** (`max`) | same | DeepSeek 88.5% vs Ember 82.8% (both ≥ 2/3; ratio 1.07 < 1.5 → wider limits) |
| `knowledge-work` | **DeepSeek V4.1 Flash 1214 Free** (`max`) | same | DeepSeek 2/2 coverage (`GDPval-AA` + `AA-Briefcase`) vs Ember 1/2 |
| `workflow-automation` | **Muse Ember 1.1 Free** (`max`) | same | DeepSeek 100.0% vs Ember 97.5% (both 1/4; ratio 1.03 < 1.5 → wider limits) |
| `long-context` | **DeepSeek V4.1 Flash 1214 Free** (`max`) | same | DeepSeek 2/2 coverage (`AA-LCR` + `MLCR-AA`) vs Ember 1/2 (and Ember 69.5% < 70% right floor); **context > 200k (~500+ pages) eliminates DeepSeek Free → Muse Ember 1.1 Free** |
| `research-synthesis` | **Muse Ember 1.1 Free** (`max`) | same | DeepSeek removed by >60% Omniscience v1.1 hallucination gate (64.2% vs 24.2%) |
| `science` | **Muse Ember 1.1 Free** (`max`) | same | DeepSeek 88.5% vs Ember 84.8% (both 3/3; ratio 1.04 < 1.5 → wider limits) |
| `doc-data-understanding` | **DeepSeek V4.1 Flash 1214 Free** (`max`) | same | DeepSeek 2/2 coverage (`MMMU-Pro` + `GDP.pdf`) vs Ember 1/2 |
| `latency-volume` | **DeepSeek V4.1 Flash 1214 Free** (`low`) | same | DeepSeek 1214 230 tok/s; Ember TTFT 22.5 s fails sub-second |
| anything else (`other`) | **Muse Ember 1.1 Free** (`max`) | same | Index v5.0.2: Ember 40.8 vs DeepSeek 40.6 |

### 40.3 Badge-table & Step 7 impact

- **15 of 40 badge cells** change first arm (`OC → FR` on 14 cells; `AG † → FR =` on `workflow-automation D = 2, R = 3`, where Muse Ember 1.1's `71.6` on AutomationBench-AA sits within `1.05` of Hydrogen `high`'s `74.4` and Ember is `n/p` on Zapier, removing Hydrogen's unopposed lead). Full 4-arm derivations live in §31 (`scripts/derive_badges.py --sync`).
- **Step 7:** Rule 10 keeps only DeepSeek's paid-line peak 2× warning; Rule 16 (Ember free-twin auto line) is withdrawn while keeping the number; Rule 17 emits `Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.` whenever `OpenCode Free:` names a model.

## 41. iteration-68 badge-discrimination study (17 Dec 2026)

Offloaded record for iteration-68 (Rule E12 + CF1/Step 6 badge-discrimination study across the 40-cell badge table).

- **40 badge cells:** **2** clean BD1 leads (both Antigravity: `deep-reasoning` `D=2, R≤2`, `science` `D=2, R≤2`), **10** `R = 3` single-anchor (`†`), **28** ties = **14** within the 1.05 band, **12** single-anchor, **2** split anchors, **0** unrated. `OpenCode Free` leads **15** cells: **0** clean, **2** `†`, **13** tie order.
- **Bar sensitivity:** at `1.03`, **5** first-arm flips; at `1.10`, **2** flips; **1.05** kept.
- **Official Terminal-Bench 4.1 (`tbench.ai` rows with 95% CIs, Claude `max` as upper bound)** tested as an extra anchor on `agentic-code` and `terminal-tool`: **0** `tie → lead` and **0** `lead → opposed` flips; **22** model pairs with overlapping CIs (`Opus 5.5`, `Fable 5.2`, `Sonnet 5.5`, `Carbon`, `Neon` all pairwise); stays a within-arm sanity check.
- **Vals rows** (`Legal Research v2`, `Tax Agent`, `Finance Agent v2.1`, `Vibe Code v1.1.1`) carry no effort rung, so `n/p` under Step 6.
- **E12 rung evidence (AA Intelligence Index v5.0.2, read 17 Dec 2026):**
  - `Claude Fable 5.2`: `high` **61.87** (`USD 9.08`/task, `15.2` min) vs `xhigh` **62.22** (`USD 14.83`/task, `24.9` min) — **+0.34** with no published interval and **+63%** cost, so the next rung sits inside the band (`max` **64.77**, `USD 26.54`/task, `42.2` min, only through M1). Fable 5.2 writes `high`, never `xhigh`.
  - `Claude Opus 5.5`: `high` **51.79** (`USD 3.46`/task, `9.0` min) vs `xhigh` **57.52** (`USD 6.05`/task, `15.6` min) — keeps `xhigh` (`max` only through M1).
- **Evaluated and not adopted (from an outside research report):**
  - **Price-based tie-break:** badge is capability-first, price never sets it.
  - **Demoting `OpenCode Free` to a side badge:** `FR` remains a full CF1 arm (Rule FR2).
  - **Merging `workflow-automation` with `orchestration`:** `orchestration` is the **O1** mechanism, not a benchmark tag.
  - **Uptime gate:** no telemetry source.
  - **CI-overlap test replacing `1.05`:** no flips where measurable.

## 42. Iteration-70 — AA v5.1 image, roster 5.6, AG+H (22 December 2026)

**Reading date:** 22 December 2026 (`kanit.csv` `okuma zamanı` column, independent Artificial Analysis rows only; vendor rows excluded). **Warning — launch day, single source:** Sonnet 5.6 / Opus 5.6 launched 21 Dec 2026; every 5.6 figure here is AA v5.1 as read on 22 Dec, one source, with no published interval on score rows (AA-Briefcase / GDPval-AA Elo intervals are in `opencode-evidence.json`). Treat leads inside the 1.05 band as provisional until a second read. The full 168-row v5.1 pull (Intelligence Index + USD/task) is in `opencode-evidence.json` `iteration_70.aa_v5_1_rows`; the table in §42.2 reproduces it.

### 42.1 Image versions, missing rows, removals

- **Versions (single-version image):** II v5.1; TB 4.1 (main anchor) / 4.0 (side, Vals); FrontierCode-AA 2.0; AutomationBench-AA v1.5; Briefcase v1.1; Omniscience v1.1; GDP.pdf v1.1; TB-Science 0.1; HLE-Diamond, CritPt, MLCR, AA-LCR, GDPval: no version label published (`n/p`).
- **Terminal anchor is TB 4.1** in the badge and pool derivations (TB 4.0 rows stay side anchors: Vals TB 4.0, and the AA TB 4.0 pool column figures where published).
- **Out of the badge until 5.6 rows publish:** Zapier AutomationBench 1.5.3 (9 Dec) and ARC-AGI-2 (15 Dec). Their evidence rows stay as history; no CF1 cell reads them.
- **Stale AA-only anchor rows removed from the pool:** AnalystAgent, Harvey LAB, Tau3 Banking, ITBench, EnterpriseOps-Gym, MMMU-Pro, Omniscience v1 index, Omniscience v1 hallucination. The pool derivation (`scripts/derive_opencode_rows.py` TAGS) no longer reads them.
- **Missing = `n/p` (never interpolated):** Sonnet/Opus 5.6 TB 4.0 at every rung and MLCR at low-xhigh (max only); Fable 5.2 MLCR low-xhigh; Helium TB 4.0, GDPval and MLCR at every rung; Neon/Hydrogen GDPval; Carbon GDPval except `high`. Pool Index v5.1 missing: GLM-5.3, Kimi K3, Muse Spark 1.3 Contributor, MiMo-V2.6-Flash, Qwen3.8 Flash, Qwen3.8 Max, DeepSeek V4 Pro, MiniMax M3, Kimi K2.7 Code, Qwen3.7 Plus, Gemini 4 Argon, Gemini 3.8 Flash.
- **Revision watch:** see §33.4 — DeepSeek 1214 refreshed in the image, served revision unchanged, no new revision recorded 22 Dec 2026.

### 42.2 v5.1 rows — Intelligence Index and USD per task (168 rows)

| Model | Basamak | II v5.1 | USD/task |
|---|---|---|---|
| Claude Fable 5.2 | low | 50.64 | 3.74 |
| Claude Fable 5.2 | medium | 53.54 | 4.61 |
| Claude Fable 5.2 | high | 58.05 | 11.00 |
| Claude Fable 5.2 | xhigh | 58.99 | 18.26 |
| Claude Fable 5.2 | max | 61.62 | 32.63 |
| Claude Haiku 5.5 | low | 17.17 | 0.18 |
| Claude Haiku 5.5 | medium | 22.10 | 0.46 |
| Claude Haiku 5.5 | high | 26.26 | 0.84 |
| Claude Haiku 5.5 | xhigh | 31.21 | 1.33 |
| Claude Haiku 5.5 | max | 34.05 | 2.28 |
| Claude Opus 4.8 | max | n/p | n/p |
| Claude Opus 5.5 | low | 31.77 | 1.16 |
| Claude Opus 5.5 | medium | 44.71 | 2.91 |
| Claude Opus 5.5 | high | 47.64 | 4.17 |
| Claude Opus 5.5 | xhigh | 53.57 | 7.40 |
| Claude Opus 5.5 | max | 55.13 | 12.22 |
| Claude Opus 5.6 | low | 58.71 | 1.44 |
| Claude Opus 5.6 | medium | 58.91 | 1.62 |
| Claude Opus 5.6 | high | 61.20 | 2.20 |
| Claude Opus 5.6 | xhigh | 61.99 | 3.48 |
| Claude Opus 5.6 | max | 64.82 | 11.56 |
| Claude Sonnet 5.5 | low | 23.09 | 0.63 |
| Claude Sonnet 5.5 | medium | 27.87 | 0.94 |
| Claude Sonnet 5.5 | high | 37.67 | 1.98 |
| Claude Sonnet 5.5 | xhigh | 46.40 | 4.96 |
| Claude Sonnet 5.5 | max | 51.96 | 12.25 |
| Claude Sonnet 5.6 | low | 45.92 | 0.56 |
| Claude Sonnet 5.6 | medium | 49.07 | 0.74 |
| Claude Sonnet 5.6 | high | 54.25 | 1.42 |
| Claude Sonnet 5.6 | xhigh | 57.40 | 2.83 |
| Claude Sonnet 5.6 | max | 59.14 | 7.89 |
| DeepSeek V4.1 Flash 1214 | high | 35.59 | 0.96 |
| DeepSeek V4.1 Flash 1214 | max | 37.67 | 0.97 |
| Gemini 4 Argon | medium | n/p | n/p |
| Gemini 4 Argon | high | n/p | n/p |
| Gemini 4 Carbon | low | 50.22 | 8.01 |
| Gemini 4 Carbon | medium | 53.39 | 7.53 |
| Gemini 4 Carbon | high | 55.12 | 8.80 |
| Gemini 4 Hydrogen | low | 22.03 | 0.41 |
| Gemini 4 Hydrogen | medium | 35.98 | 0.90 |
| Gemini 4 Hydrogen | high | 46.77 | 2.17 |
| Gemini 4 Hydrogen | xhigh | 49.93 | 3.61 |
| Gemini 4 Neon | low | 38.80 | 1.02 |
| Gemini 4 Neon | medium | 50.51 | 2.18 |
| Gemini 4 Neon | high | 56.83 | 4.39 |
| Gemini 4 Neon | xhigh | 59.10 | 7.52 |
| Gemini Helium | low | 25.11 | 0.21 |
| Gemini Helium | medium | 39.92 | 0.91 |
| Gemini Helium | high | 49.81 | 2.28 |
| Gemini Helium | xhigh | 54.76 | 3.80 |
| Gemini Helium | minimal | 20.88 | 0.15 |
| GLM-5.3 | low | n/p | n/p |
| GLM-5.3 | max | n/p | n/p |
| GLM-5.3-Flash | max | 25.90 | 0.81 |
| GLM-5.4 | low | 26.55 | 3.47 |
| GLM-5.4 | high | n/p | n/p |
| GLM-5.4 | max | 37.17 | 6.62 |
| GPT-6 Luna | low | 8.92 | 0.00 |
| GPT-6 Luna | medium | 16.28 | 0.05 |
| GPT-6 Luna | high | 18.77 | 0.11 |
| GPT-6 Luna | xhigh | 20.57 | 0.16 |
| GPT-6 Luna | max | 24.39 | 0.27 |
| Grok 4.7 | low | 27.81 | 4.28 |
| Grok 4.7 | high | 33.31 | 11.31 |
| Grok 4.7 | xhigh | 34.01 | 14.89 |
| Kimi K3 | low | n/p | n/p |
| Kimi K3 | max | n/p | n/p |
| Kimi K3.1 Pro | high | n/p | n/p |
| Kimi K3.1 Pro | max | 43.06 | 4.59 |
| MiMo-V2.6-Flash | n/p | n/p | n/p |
| MiMo-V2.6-Pro | n/p | 27.43 | 0.32 |
| MiniMax-M4 | low | 36.88 | 1.49 |
| MiniMax-M4 | medium | n/p | n/p |
| MiniMax-M4 | high | n/p | n/p |
| MiniMax-M4 | xhigh | n/p | n/p |
| MiniMax-M4 | max | 42.71 | 1.91 |
| Muse Ember 1.1 | high | 33.57 | 0.06 |
| Muse Ember 1.1 | xhigh | 35.44 | 0.07 |
| Muse Ember 1.1 | max | 37.09 | 0.09 |
| Qwen3.8 Max | xhigh | n/p | n/p |
| Qwen4 Max | xhigh | 39.24 | 3.72 |
| Step 5 | n/p | 36.45 | 1.93 |
| Tencent Hy4 | high | 32.22 | 1.19 |
| Tencent Hy4 Flash | high | 22.25 | 0.07 |

### 42.3 Applied to the evidence; derivation effect

- `skill/opencode-evidence.json` rebuilt from `kanit.csv` (Claude rows at the S-B2 rungs, Gemini rows incl. Helium, pool rows at each model's written rung; AA-Briefcase/GDPval intervals from the same AA pages) plus the `iteration_70` record. The Index anchor key is now `AA Intelligence Index v5.1` in the live tables.
- **Badge derivation (S-B2 + AG+H, TB 4.1, Zapier/ARC out) vs iteration-69:** 32 of 40 cells change, first arm in 23 (Claude 14, OpenCode Free 14, Antigravity 10, OpenCode 2). Goldens (derived fields): 63 of 76 live cases change (29 badge flips, 57 Antigravity lines); grader self-test 78/78. Per-cell orders are generated into §31 by `scripts/derive_badges.py --sync`; the structural exceptions (analysis variant, Rule M1, arm-dropping) are enumerated in `check_derived` and the `SKILL.md` badge-table footnote.
- **Rule AG2 is AG+H:** `D <= 1` Helium `low`; `D = 2` Helium `high` except research-synthesis, doc-data-understanding and long-context (Hydrogen `high`); `D = 3` unchanged except knowledge-work (Helium `xhigh`). Helium dominates Hydrogen at the same rung on list price (USD 1.50/7.50), Index and reasoning tokens, with the three §42.1 exceptions.
- **A1-OC premium names unchanged** (GLM-5.3 / Kimi K3.1 Pro / Qwen3.8 Max). Open work recorded, not applied: v5.1 candidates Kimi K3.1 Pro (strong), Qwen4 Max for knowledge-work in place of Qwen3.8 Max, GLM-5.3 weak as an agentic/terminal premium (MiniMax M4 / GLM-5.4 score higher on TB).

## 43. Iteration-72 — computer-use rows for Claude and Antigravity (22 December 2026)

No row is comparable at the rungs the router writes, so Rule BR1 treats browser work as a tie. Data: `opencode-evidence.json` → `browser`.

| Model | OSWorld 2.1 | Mode | Rung | Quote | Source |
|---|---|---|---|---|---|
| Gemini 4 Carbon | 81.5% | offline subset | n/p | "Offline subset" | https://deepmind.google/models/model-cards/gemini-4-carbon/ |
| Gemini 4 Hydrogen | 77.6% | offline subset | n/p | "Offline subset" | https://deepmind.google/models/model-cards/gemini-4-hydrogen/ |
| Claude Opus 5.6 | 89.9% | offline set, partial | n/p | "OSWorld 2.1 offline set, partial" | https://llm-stats.com/blog/research/claude-opus-5-6-sonnet-5-6-launch |
| Claude Sonnet 5.6 | 89.1% | offline set, partial | n/p | "OSWorld 2.1 offline set, partial" | https://llm-stats.com/blog/research/claude-opus-5-6-sonnet-5-6-launch |
| Claude Opus 5.6 | 57.6% | offline, strict | n/p | "OSWorld 2.1 offline, strict" | https://llm-stats.com/blog/research/claude-opus-5-6-sonnet-5-6-launch |
| Claude Sonnet 5.6 | 56.1% | offline, strict | n/p | "OSWorld 2.1 offline, strict" | https://llm-stats.com/blog/research/claude-opus-5-6-sonnet-5-6-launch |
| Gemini 4 Neon | n/p | — | — | no OSWorld row on the card | https://deepmind.google/models/model-cards/gemini-4-neon/ |
| Gemini Helium | n/p | — | — | no OSWorld row on the card | https://deepmind.google/models/model-cards/gemini-helium/ |

- **Why excluded:** all are vendor self-reported; no row states its rung (Anthropic's page only says scores are "at each model's highest effort setting where reported"); Google does not say whether "Offline subset" is partial or strict; the two models the browser cell runs on Antigravity (Helium, Neon) have no row at all.
- **Secondary source:** the Claude 5.6 figures come from llm-stats, which cites Anthropic's system card (Table 8.1.A, §8.13.3). The card itself was not read (PDF over the fetch limit). The OSWorld leaderboard was not read (TLS certificate error).
- **OSWorld is a desktop benchmark:** it covers desktop applications as well as a browser, so even a comparable row would be indirect evidence for browser-only work.

## 44. Iteration-75 — OpenCode Go catalogue update (24 December 2026)

Reader report of 24 Dec 2026 (Go console screenshot cross-checked against https://opencode.ai/go,
https://opencode.ai/docs/go/, https://opencode.ai/inference/go/v1/models (42 records: 34 chat + 5 decision
+ 3 embedding), models.dev `opencode-go`, Zen docs/endpoint, and plain-GET Artificial Analysis pages).
No figure below comes from a third-party cross-check repo. AA values are recorded as totals only;
sub-rows that a plain GET could not separate stay **n/p** (browser/screenshot needed).

### 44.1 Catalogue and limits

- **34 chat models** on the Go page/endpoint; the 5-hour (20%) and weekly (50%) windows and the shared
  USD 10/month allowance are unchanged (CAP1 stands). Go Plus USD 40; Go Teams USD 20/member (each
  model's limit USD 5 over Go) is noted in the pool header only — the router's Go USD 10 basis is unchanged.
- **Muse Spark 1.3 Contributor left Go** (absent from the console and the endpoint; models.dev marks
  `muse-spark-1.3-contributor` Deprecated; the paid Zen `muse-spark-1.3` is outside the Go allowance and
  was not added). Removed from the pool (26 → 25 rated); tier **N is empty**. Rule NC1 keeps only its
  Antigravity part (`AG-OPT` unlock); Step 1's confidential row is now generic (models that train on
  prompts), and Step 7 rule 9 (the Spark data-policy line) is withdrawn. No golden ever named it.
- **Step 5: Go limit USD 60 (promo) → USD 15** (Go Plus USD 60, Teams USD 20; 426 req/5h). The Arena
  cost is still the old **proxy** snapshot ("Step 5 Preview" p50 USD 0.79, 12 Dec 2026), so
  `tasks/mo = round(15 / 0.79) = 19`, share **5.27%** — above the VR1 2% ceiling, so the tier moves
  **B → P** by the derivation script (marked proxy/old wherever the figure stands).
- **Derivation effect (report expected none; the script says otherwise):** Step 5 leaving the VR1
  candidate set renormalises `perf` on `research-synthesis`, and the right column's `#2` moves
  **GLM-5.3 → GLM-5.3-Flash** (tie E-ratio 1.15 < 1.5 → higher perf; GLM-5.3-Flash perf 75.1%).
  The left column, every GM1 row (Argon `#1`, former `#1` stays `#2`), all badge cells and every
  golden/output are unchanged (`derive_goldens.py --check` and `--check-pairs` pass unchanged).
- Unchanged limits spot-checked: Muse Ember 1.1 USD 60, DeepSeek V4.1 Flash 1214 USD 100,
  GLM-5.3 USD 200, Hy4 flash USD 100, Argon USD 15 (GM1 stands).

### 44.2 New models — unrated / never selected (watch only)

- **Kimi K3.2 Flash** (Go cap USD 15; 1M/1M; efforts low·high·max, default high; training false, ZDR).
  AA Intelligence Index **43.65 on v5.1.1** (plain GET meta/JSON) — but the pool is frozen on v5.1 and
  there is no Arena p50, so `tasks/mo` is n/p and it is **unrated/never selected**. Watch: revisit only
  with a full AA v5.1.1 pool re-read plus an Arena read. TB/hallucination/tok-s sub-rows: n/p.
- **SubQ Savant 1.5** (cap USD 30; 4M context; beta; limited regions; 30-day retention, no training).
  AA II **37.52 on v5.1.1** — same treatment: **unrated/never selected**, watch only.
- **SubQ Savant 1.4** (paid beta now listed, cap USD 30; no AA page, 404) — **unrated/never selected**;
  its Free form was already never selected. The 4M context makes 1.5 a future `long-context` candidate
  only after the v5.1.1 re-read and an Arena row.
- **Fast variants** (GLM-5.3 Fast and Kimi K3.1 Pro Fast, cap USD 20 at twice the base price; DeepSeek
  V4.1 Flash 1214 Fast, cap USD 20): same canonical models as their bases, no separate AA/Arena row,
  request counts far below the bases — **never selected** stands (D5).
- **GPT-5.6 Luna** is in the console (cap USD 15) but is a different model from GPT 6 Luna
  (canonical `openai/gpt-5.6-luna`, USD 0.20/1.20 vs 0.10/0.50) and its AA page is a comparison page
  with no verifiable served match — **legacy never selected** stands (D6; the pool note now says
  "not GPT 6 Luna").
- **MiniMax M3.1 Flash and LongCat-2.5** are console-listed but unrated (AA II n/p for both; no AA
  slug for LongCat 2.5) — **never selected** stands (D8).

### 44.3 Names, free lane, and the AA version freeze

- **Hy4 flash:** the Go endpoint display name is now "Hy4.1 flash" (same `id: hy4-flash`, cap USD 100,
  same model). The pool keeps the name `Hy4 flash` (all evidence keys) with the endpoint name noted in
  its row; no selection effect. FR1's `hy4-flash-free` exclusion already rested on the >60% hall gate,
  not on training (Zen docs now also state no-training/ZDR for it) — exclusion stands (D7).
- **Free lane (D10, notes only — the candidate pair is unchanged):** Zen docs now state
  `muse-ember-1.1-free` is certain-regions only with 30-day retention, and its endpoint modality is
  text+image+video+pdf (FR2's "unverified" note narrowed to DeepSeek Free). Go's FAQ says free models
  carry a daily request limit (number n/p); a stated free-quota problem already removes FR in FR2 (d).
  The Go ∞ models (Beam Contributor, Iceman Contributor Free) train on prompts and stay never selected.
- **AA v5.1.1 is not adopted** (D9/owner decision): AA pages now publish Intelligence Index **v5.1.1**.
  The pool stays on the frozen v5.1 image (22 Dec 2026); v5.1.1 totals for the two new models above are
  recorded here as n/p for the pool, never mixed into a v5.1 row. A switch needs one full re-read
  (whole pool, single version, plus Arena) — deferred to the next scheduled read (1 Jan 2026 per the
  owner decision), not this iteration.
- **Still n/p:** Arena p50 for Kimi K3.2 Flash, SubQ 1.5/1.4, Fast variants, GPT-5.6 Luna, LongCat-2.5;
  AA sub-rows and Vals TB 4.1 for Kimi K3.2 Flash / SubQ 1.5; GPT-5.6 Luna served-match; the free daily
  limit count and free-offer end dates; LongCat-2.5 effort steps.

## 45. Iteration-76 — SubQ Savant limits doubled (29 December 2026)

Go re-read of 29 Dec 2026: the user's console screenshot (Go Limits tab, TR) cross-checked against
https://opencode.ai/go , https://opencode.ai/docs/go/ , https://opencode.ai/inference/go/v1/models ,
https://opencode.ai/inference/v1/models (Zen catalogue), https://models.dev/providers/opencode-go
(56 records, unchanged), and plain-GET Artificial Analysis pages. No figure below comes from a
third-party cross-check; unreadable values stay **n/p**.

- **Only change vs the 24 Dec read (§44): SubQ Savant 1.4 and 1.5 limits doubled.** Monthly limit
  Go **USD 30 → 60**, Go Plus **USD 120 → 240** (endpoint Teams USD 35 → 65; go page + endpoint
  `go.monthly_usage`); estimated requests/5h Go **7,020 → 14,000**, Go Plus **28,100 → 56,100**
  (go page + screenshot). In the console order they now sit after LongCat-2.5 (11,400/5h).
- **Unchanged (verified row by row against §44.2):** the other 32 chat models' limits, including
  every rated-pool cap (Step 5 USD 15, Muse Ember 1.1 USD 60, GLM-5.3 USD 200, Hy4 flash USD 100,
  Gemini 4 Argon USD 15) — 34 chat models / 42 endpoint records, Go USD 10 / Go Plus USD 40, the
  5-hour 20% and weekly 50% windows. SubQ price (USD 0.10/0.50 per 1M), 4,194,304 context, efforts
  low·high·max, beta status, limited regions and 30-day no-training retention all stand
  (endpoint + docs/go privacy table). The Zen catalogue is still 145 records / 93 chat and both
  proven free twins are unchanged (`deepseek-v4.1-flash-free` 200k/32k,
  `muse-ember-1.1-free` 1M/270k); no new free id, and the Go ∞ training models (Beam Contributor,
  Iceman Contributor Free) stay never selected.
- **AA still publishes v5.1.1** (plain GET meta: SubQ Savant 1.5 scores 38, Kimi K3.2 Flash 44,
  rounded — the same totals as §44); SubQ Savant 1.4's AA page is still 404. Per the owner decision
  v5.1.1 is **not adopted** (pool re-read deferred to 1 Jan); the pool stays on frozen v5.1, so no
  AA figure here enters a pool row.
- **Effect: none on routing.** SubQ Savant 1.4/1.5 stay **unrated/never selected**: with no Arena
  p50 their `tasks/mo` is n/p, so VR1 never emits them as `#1`/`#2`, and the doubled cap alone
  changes no share. No pair, badge cell, Free pick or golden moves (`derive_goldens.py --check`
  and `--check-pairs` pass unchanged). §44.2's "cap USD 30" for both SubQ models is superseded
  by this section; everything else in §44 stands.
- **Still n/p:** the §44.3 list (Arena p50 for the watch models, AA sub-rows for Kimi K3.2 Flash /
  SubQ 1.5, GPT-5.6 Luna served-match, the free daily-limit count and free-offer end dates,
  LongCat-2.5 effort steps). No cold run was made for this facts-only iteration.

## 46. Iteration-79 — yearly refresh: AA v5.1.1, Arena 28 Dec, Go 29 Dec (29 December 2026)

Read 29 Dec 2026 from saved page images (artificialanalysis.ai leaderboard, evaluation and model pages; arena.ai/leaderboard/agent; the OpenCode Go console). This supersedes the "v5.1.1 is not adopted" notes of §44–§45 and the launch-day, single-source warning of §42: the Claude 5.6 rows read the same a week later.

- **Version:** AA Intelligence Index **v5.1.1** (AA changelog, 23 Dec 2026: TB 4.1 and TB-Science 0.1 re-run on `mini-swe-agent 3.1.0`). The frozen v4.3.2 column is untouched and no computation mixes versions.
- **Precision:** AA prints the Index and Omniscience as whole numbers and the other scores with one decimal. Where the benchmark version did not change and the stored 22 Dec value rounds to the new reading, the longer stored value stays (MiMo-V2.6-Pro hallucination: page 60%, stored 60.22). Deriving with the printed values instead gives the same table.
- **Not mixed:** Index, TB 4.1 and TB-Science rows without a 29 Dec reading (Kimi K3, Qwen3.8 Max, the 5.5 legacy rows, unread rungs) are in `iteration_79.superseded_22dec`, never in a derivation. Elo rows carry an interval only where the page printed one.
- **New row:** Gemini Helium `xhigh` MLCR-AA 35.6; Helium `high` is still n/p, so Rule AG2 is unchanged.

### 46.1 Pool rows (each model's written rung)

| Model | II | TB 4.1 | FC 2.0 | HLE-D | CritPt v2 | TB-Sci | AutoB | GDP.pdf | MLCR | Briefcase | GDPval | Omni acc | Omni hall |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MiMo-V2.6-Pro | 27 | 35.9 | 23.97 | 15.2 | 34 | 5.7 | 56.2 | 35.6 | 12.78 | 1508 | 1693 | 34.8 | 60.22 |
| GLM-5.3 | n/p | 40.9 | 21.59 | 17.9 | 33.5 | 9.5 | n/p | n/p | 17.22 | 1491 | 1665 | 32.33 | 38.87 |
| Kimi K3 | n/p | n/p | n/p | 26.9 | 40.5 | n/p | n/p | n/p | 21.67 | 1493.38 | 1521.12 | n/p | n/p |
| Grok 4.7 | 34 | 25.3 | 28.88 | 23.2 | 33.5 | 13.3 | 68.67 | 45.2 | 20 | 1629 | 1719 | 42.7 | 20.01 |
| GLM-5.3-Flash | 26 | 32.8 | 17.2 | 18.2 | 24.5 | 4.8 | 53.99 | 30.8 | 11.67 | 1443 | 1649.45 | 28.2 | 38.35 |
| MiMo-V2.6-Flash | n/p | 23.7 | 21.62 | 13.7 | 29.5 | 4.3 | 52.42 | n/p | 11.67 | 1487 | 1625 | 27.2 | 52.24 |
| DeepSeek V4.1 Flash | 40 | 55.6 | 28.4 | 33.1 | 42 | 41.4 | 75.77 | 38.8 | 32.22 | 1632 | n/p | 38.77 | 64.18 |
| GPT 6 Luna | 24 | 12.6 | 25.17 | 22.2 | 42.5 | 8.6 | 45.9 | 39.4 | 26.11 | 1334 | 1446.36 | 39.63 | 79.35 |
| Qwen3.8 Max | n/p | n/p | 23.63 | 24 | 29.5 | n/p | n/p | n/p | 20 | 1594.1 | 1677.99 | 29.53 | 27.06 |
| Claude Haiku 5.5 | 34 | 34.3 | 34.93 | 29.6 | 43.5 | 20 | 45.87 | 35.8 | 35 | 1567 | 1632 | 34.67 | 34.23 |
| Gemini 4 Argon | n/p | 58.1 | 25.71 | 56.7 | 52.5 | 52.9 | 76.56 | n/p | 13.89 | 1480 | 1636.15 | 48.3 | 4.26 |
| Kimi K3.1 Pro | 43 | 69.2 | 25.45 | 37.3 | 39 | 34.3 | 73.16 | 50.6 | 38.33 | 1663 | 1857 | 48.93 | 37.34 |
| Hy4 | 32 | 37.9 | 31.22 | 32.7 | 39 | 12.9 | 68.95 | 40 | 32.78 | 1441 | n/p | 49.97 | 89.07 |
| Qwen4 Max | 39 | 49.5 | 26.45 | 44.9 | 43 | 23.3 | 73.63 | 35 | 19.44 | 1679 | 1815 | 43.7 | 28.42 |
| GLM-5.4 | 37 | 46.5 | 28.24 | 36.9 | 52 | 24.8 | 57.58 | 42.8 | 20.56 | 1653 | n/p | 26.03 | 11.94 |
| MiniMax M4 | 43 | 58.6 | 32.92 | 43.7 | 49 | 46.2 | 71.43 | 35.6 | 33.89 | 1623 | n/p | 40.97 | 41.61 |
| Muse Ember 1.1 | 37 | 54 | 29.73 | 29 | 46.5 | 29 | 61.44 | 43 | 22.78 | 1568 | n/p | 24.97 | 24.17 |
| Step 5 | 37 | 45.5 | 25.05 | 43.5 | 47 | 22.9 | 63.26 | 33.2 | 32.78 | 1473 | n/p | 50.13 | 36.1 |
| Hy4 flash | 22 | 17.2 | 19.96 | 17.9 | 31 | 4.3 | 59.74 | 37.8 | n/p | 1324 | n/p | 35.2 | 92.39 |
| Kimi K3.2 Flash | 44 | 58.6 | 30.3 | 39.3 | 35.5 | 37.6 | 75.7 | 49 | 25.6 | 1747 | n/p | 36 | 31 |

Kimi K3.2 Flash by rung (Index / TB 4.1 / FC 2.0 / HLE-D / hallucination): `xhigh` 41 / 53 / 29 / 34 / 56%, `high` 39 / 55 / 25 / 28 / 60%, `medium` 33 / 47 / 19 / 18 / 71%, `low` 28 / 36 / 10 / 13 / 76%; `max` 141 tok/s, first answer 36.7 s.

### 46.2 Arena cost p50 → tasks/mo (Agent Arena Index, 28 Dec 2026, 5,729,549 sessions)

`tasks/mo = round(cap ÷ p50)`, `share = 100 ÷ tasks/mo` (Rule VR1). Preliminary rows: Kimi K3.2 Flash, Hy4, Muse Ember 1.1, Hy4.1 Flash.

| Model | cap USD | p50 15 Dec → 28 Dec | tasks/mo | share % | tier |
|---|---|---|---|---|---|
| MiMo-V2.6-Pro | 15 | 0.17 → 0.16 | 94 | 1.06 | B |
| GLM-5.3 | 200 | 1.26 → 1.05 | 190 | 0.53 | B |
| Kimi K3 | 15 | 1.34 → 1.19 | 13 | 7.69 | P |
| Grok 4.7 | 15 | 3.53 → 3.47 | 4 | 25.00 | P |
| GLM-5.3-Flash | 60 | 0.19 → 0.16 | 375 | 0.27 | B |
| MiMo-V2.6-Flash | 60 | 0.07 → 0.07 | 857 | 0.12 | B |
| DeepSeek V4.1 Flash | 100 | 0.15 → 0.16 | 625 | 0.16 | B |
| GPT 6 Luna | 15 | 0.10 → 0.10 | 150 | 0.67 | B |
| Qwen3.8 Max | 15 | 1.65 → 1.55 | 10 | 10.00 | P |
| MiniMax M3 | 60 | 0.43 → 0.53 | 113 | 0.88 | D |
| Qwen3.7 Plus | 60 | 0.18 → 0.17 | 353 | 0.28 | D |
| Claude Haiku 5.5 | 15 | 0.14 → 0.11 | 136 | 0.74 | D |
| Gemini 4 Argon | 15 | 1.20 → 1.02 | 15 | 6.67 | G |
| Kimi K3.1 Pro | 60 | 1.51 → 1.32 | 45 | 2.22 | P |
| Hy4 | 60 | 0.57 → 0.57 | 105 | 0.95 | B |
| Qwen4 Max | 15 | 1.91 → 1.90 | 8 | 12.50 | P |
| GLM-5.4 | 15 | 0.99 → 1.01 | 15 | 6.67 | P |
| MiniMax M4 | 15 | 0.66 → 0.66 | 23 | 4.35 | P |
| Muse Ember 1.1 | 60 | 0.03 → 0.06 | 1000 | 0.10 | B |
| Step 5 | 15 | 0.79 → 0.77 | 19 | 5.26 | P |
| Hy4 flash | 100 | 0.03 → 0.07 | 1429 | 0.07 | B |
| Kimi K3.2 Flash | 15 | n/p → 0.31 | 48 | 2.08 | P |

### 46.3 Go limits (console, 29 Dec 2026, 34 models)

| Model | Go: requests/5h · USD/month | Go Plus: requests/5h · USD/month |
|---|---|---|
| Kimi K3 | 98 · 15 | 392 · 60 |
| GLM-5.3 Fast | 105 · 20 | 418 · 80 |
| Kimi K3.1 Pro Fast | 117 · 20 | 468 · 80 |
| Gemini 4 Argon | 142 · 15 | 566 · 60 |
| Qwen3.8 Max | 162 · 15 | 647 · 60 |
| Grok 4.7 | 169 · 15 | 676 · 60 |
| GLM-5.4 | 198 · 15 | 792 · 60 |
| Step 5 | 426 · 15 | 1,700 · 60 |
| Qwen4 Max | 463 · 15 | 1,850 · 60 |
| Kimi K3.1 Pro | 588 · 60 | 1,180 · 120 |
| MiniMax M4 | 790 · 15 | 3,160 · 60 |
| DeepSeek V4 Pro | 1,040 · 15 | 4,180 · 60 |
| GPT-5.6 Luna | 2,050 · 15 | 8,200 · 60 |
| GLM-5.3 | 2,640 · 200 | 5,280 · 400 |
| Kimi K3.2 Flash | 2,650 · 15 | 10,600 · 60 |
| Hy4 | 2,710 · 60 | 10,800 · 240 |
| MiniMax-M3 | 3,210 · 60 | 9,620 · 180 |
| MiMo-V2.6-Pro | 3,260 · 15 | 13,000 · 60 |
| Claude Haiku 5.5 | 3,850 · 15 | 15,400 · 60 |
| MiniMax M3.1 Flash | 3,880 · 20 | 15,500 · 80 |
| GPT-6 Luna | 4,230 · 15 | 16,900 · 60 |
| DeepSeek V4.1 Flash 1214 Fast | 4,300 · 20 | 17,200 · 80 |
| Qwen3.7 Plus | 4,310 · 60 | 12,900 · 180 |
| Qwen3.8 Flash | 5,400 · 30 | 16,200 · 90 |
| GLM-5.3-Flash | 6,320 · 60 | 18,900 · 180 |
| LongCat-2.5 | 11,400 · 60 | 45,700 · 240 |
| SubQ Savant 1.4 | 14,000 · 60 | 56,100 · 240 |
| SubQ Savant 1.5 | 14,000 · 60 | 56,100 · 240 |
| MiMo-V2.6-Flash | 30,100 · 60 | 60,200 · 120 |
| Muse Ember 1.1 | 41,200 · 60 | 165,000 · 240 |
| DeepSeek V4.1 Flash 1214 | 43,300 · 100 | 86,700 · 200 |
| Hy4.1 flash | 60,700 · 100 | 121,000 · 200 |
| Beam Contributor | ∞ / ∞ | ∞ / ∞ |
| Iceman Contributor Free | ∞ / ∞ | ∞ / ∞ |

No pool cap changed against §45. Still unrated and never selected: SubQ Savant 1.5 and 1.4 (no Arena row), MiniMax M3.1 Flash, LongCat-2.5 and the Fast variants.

### 46.4 Effect

- Pairs, the Free pick, Antigravity cells, first arms and every golden's expected lines: unchanged. Three fallback orders move: `science D=2,R=3`, and `anything else` at `D=2,R=3` and `D=3,R=3` (§31).
- One new masking exception: `anything else D=3,R≤2` without Claude gives OpenCode, not Antigravity. DeepSeek reads 40 against Neon's 59 (0.678), inside Rule TL1's 1/1.5 band; on v5.1 it was 37.67 against 59.1 (0.637), outside it. The margin is thin: with whole-number readings the true ratio could fall just below 0.667.
- Kimi K3.2 Flash: 100 ÷ 48 = 2.08% is above the 2% ceiling → tier **P**, never `#1`/`#2`, not in Rule A1-OC, and no effort rung is written for it.
