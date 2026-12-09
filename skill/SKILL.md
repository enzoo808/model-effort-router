---
name: model-secici
description: >-
  Routes a prompt: which model + effort on Claude (Haiku 5.5 / Sonnet 5.5 /
  Opus 5.5 / Opus 4.8 / Fable 5.2), on Antigravity (Gemini 4 Neon / Carbon /
  Hydrogen, when allowed) and on OpenCode (two models out of the 23 it
  rates — Go's routable tier and Go's Gemini 4 Argon for hard cases (NC1) —
  each with an effort), and which ecosystem to use — the one whose model works
  best for the prompt. Use for "which model / effort / AI should I use" or
  /model-secici.
---

# Claude, Antigravity & OpenCode model / effort router

<!-- routing-policy-version: iteration-51 -->

Route the user's prompt — **do not run it**. Print four lines: **Claude**, **Antigravity** (one model, Rule AG2), **OpenCode** (**two** models, `#1` / `#2`, each with its own
effort) and `Evidence:`, and mark one ecosystem `✅ RECOMMENDED AI` — **the model that works best for this prompt** (Rule CF1).

**Principle.** Each arm line is the most fit pick for its own arm and independent of the other two — sufficient for the task, neither stronger or pricier than needed nor too small (Claude by depth class, Antigravity by the same classes, OpenCode by VR1). Rule CF1 compares those three lines on the task's own anchors at each line's rung: a candidate takes the badge only on a clean two-anchor lead (BD1) — or at `R = 3` on a single unopposed measurement — else fixed order OpenCode, Antigravity, Claude decides; quota never sets the badge (the user names reached limits, CF1 b). Inside
OpenCode, pick the pair on the **price-performance tier** of the Go pool and the lowest-quota model × effort that stays on the frontier. Protected resources: Claude's 5-hour
window and Go's **one shared allowance** (plan USD 10/month; 5-hour window = 20% of it,
weekly 50%; a model's monthly limit is its weight on it, Rule CAP1) — seven Go models sit above
the share ceiling (2% of it per real task) or have no share yet and are kept out of the default pairs (Rule VR1). Gemini 4 Argon (hard cases, non-confidential only) and
the unmeasured free lane: Rules GM1, NC1, FR1. Antigravity (Google AI Pro) spends its own Gemini quota, shown only as percentages: Rules AG1–AG2. When in doubt, round **down**.

**Run Steps 0–6 in one pass, silently.** If Step 0 is clean and no gate fires,
score once — do not re-derive. Emit only the output lines. `opencode-benchmarks.md`
and `reference.md` are audit data — never load them
to route.

**Claude roster (1 Dec 2026):**

| Model | Role |
|---|---|
| **Haiku 5.5** | **Light-quota pick** for small, shallow work (Rule H1). 1M context, effort `low`…`max`, API default `medium`. AA v4.3.2: High 38, Max 43 (E8) against Sonnet 5.5 High 47; v5: Haiku medium 25, Sonnet low 26 |
| Haiku 4.5 | Legacy — **never selected** (still Active; the "not sooner than 15 Oct 2026" floor has passed, no retirement announced) |
| Sonnet 5.5 | Daily work, **default start**. 1M |
| **Opus 5.5** | **Flagship** for complex agentic code. 1M, API default effort `medium` |
| Opus 4.8 | Legacy — only role: the offensive-security gate (Anthropic re-runs blocked cyber requests on it). Its fast mode was removed 30 Nov 2026 |
| **Fable 5.2** | Frontier scale (1000+ files), biology-adjacent R&D. 1M, API default effort `high` (Claude Code and the apps: `medium`). Fable 5.1 is legacy. Its classifiers block high-risk cyber work and can block research biology (a blocked cyber request is re-run on Opus 4.8, a biology one on Opus 5) |
| Mythos 5.2 | = Fable 5.2 without the cyber and biology safeguards; **verified organisations only** (Cyber Verification Program, Life Sciences Verification Program). Mythos 5.1 is legacy |

**OpenCode pool — the 23 rated models** (plan: Go, USD 10/month — Go Plus, USD 40, raises each limit 2–4×). `II` = AA
Intelligence Index **v4.3.2**, frozen (Max unless noted); `II v5` = AA Intelligence Index v5.0.2 (24 Nov 2026), read 1 Dec 2026; USD/task in parentheses re-read 1 Dec (only Gemini 4 Argon moved),
shown as `index (USD/task)` — **the two versions are never compared with each other**; `n/p` = not published or not
re-read. `TB` = AA Terminal-Bench 4.0; 4.1 (same 66 tasks, new verifiers, ≤ 3 points) is never a second 4.0 measurement and Vals' rows stay on 4.0, `USD/task` = AA cost per index task,
`cap` = the model's Go monthly limit, its weight on the shared allowance (`—` = not on Go), `tasks/mo` = `cap ÷ Arena p50 cost per real agent task` (how many real tasks the month's allowance buys if spent on that model alone; ONE Arena snapshot for every row — the page headed 22 Nov 2026, read 1 Dec, cost p50 only; the Notes' Arena scores stay the dated 13 Nov rows; Rule VR1
sets the tier by it: routable when the share is at or below 2%). Tier: **B** routable (VR1), **P** above the share ceiling or n/p — A1-OC only, **G** Gemini (Go's Google flagship, hard
cases only, NC1, Rule GM1), **N** non-confidential only (NC1), **D** dominated, **—** unrated (never selected). Full data, contexts and sources:
`opencode-benchmarks.md`.

| # | Model | II | TB | USD/task | II v5 (USD/task) | cap | tasks/mo | tier | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **MiMo-V2.6-Pro** | **46** | 35 | **0.13** | 30 (0.26) | 15 | 79 | B | Best index per dollar; leads SciCode in the routable tier (60.9); Hy4 leads HLE-D / CritPt v2 / AA TB 4.0; takes images; **no effort variant** |
| 2 | **GLM-5.3** | 45 | **42** | 2.01 | 32 (5.01) | 200 | 155 | **B** | Best open coder (TB 4.0 42, DeepSWE 72.0, FrontierSWE v2 30.2); hallucination 38.9% on Omniscience v1.1 — Argon 4.3% is the lowest rated. Text-only. Cap USD 200; routable under VR1 — share 0.65% |
| 3 | **Kimi K3** | 44 | 13 | 2.00 | n/p | 15 | 9 | **P** | Contested coder; best AA-LCR (88.7); weak prompt-injection resistance; `max` only; no AA v5 row — A1-OC uses Kimi K3.1 Pro instead |
| 4 | **Grok 4.7** | 46 | 26 | 3.74 | 35 (7.77) | 15 | 4 | **P** | Not the Elo leader (GDPval-AA 1715 vs DeepSeek 1746; Briefcase 1644 vs Qwen4 Max 1686); 25% of the allowance per real task; **30-day retention**; 500k context |
| 5 | **Muse Spark 1.3 Contributor** | **48** | 33 | ~0.10 | n/p | 60 | 103 | N | **Trains on your prompts** — NC1 only |
| 6 | **GLM-5.3-Flash** | 42 | 33 | 0.25 | 28 (0.58) | 60 | 273 | B | **`D ≤ 1` #1**; text + image |
| 7 | **MiMo-V2.6-Flash** | 38 | 23 | **0.06** | 27 (0.13) | 60 | 750 | B | Cheapest; no effort variant |
| 8 | **DeepSeek V4.1 Flash** | n/p | 34 | n/p | 32 (0.60) | 100 | 588 | B | **Go serves the 1017 build** (models.dev: Go and Free moved to it on 2026-10-20); every figure here is the **1017 revision** (AA v5 32 @ USD 0.60, TB 4.0 34, GDPval-AA 1746, Briefcase 1570); **hallucination 64.1% on Omniscience v1.1 — kept out of factual recall**; 142 tok/s. No v4.3.2 row exists (`n/p`). Peak hours 2×; cap USD 100 |
| 9 | **GPT 6 Luna** | 38 | 13 | 0.07 | 28 (0.15) | 15 | 136 | N | Fast bulk; **30-day retention**; never agentic |
| 10 | Qwen3.8 Flash | n/p | n/p | n/p | n/p | 30 | n/p | — | **Never selected (unrated)** — no independent row for the served model: the AA/Arena "Qwen3.8-Flash-Next" rows are a different model (open-weights, 256k). Go's own listing: 1M context; takes images |
| 11 | **Qwen3.8 Max** | 45 | 39 | 5.41 | 34 (10.02) † | 15 | 10 | **P** | A1-OC only. † AA tests the "0902" revision; Go's is n/p |
| 12 | DeepSeek V4 Pro | 36 | 14 | 0.67 | n/p | 15 | n/p | D | Dominated by V4.1 Flash |
| 13 | MiniMax M3 | 29 | 2 | 0.51 | 19 (1.29) | 60 | 75 | D | Dominated |
| 14 | Kimi K2.7 Code | 26 | 1 | 0.54 | n/p | — | n/p | D | Dominated; left Go 1 Dec |
| 15 | Qwen3.7 Plus | 25 | 1 | 0.22 | n/p | 60 | 353 | D | Dominated |
| 16 | Claude Haiku 5.5 | 43 | 33 | 0.21 | 37 (0.41) | 15 | 100 | D | Dominated on Go (E9), 30-day retention; its home is the Claude line (H1) |
| 17 | **Gemini 4 Argon** | **53** (High) | 57 | 1.99 | 51 (7.06) | 15 | 11 | **G** | **`opencode-go/gemini-4-argon`**: not trained on, 55-day retention (docs/go, 1 Dec 2026). Cap USD 15 (Go Plus USD 60; console, 3 Dec 2026); Omniscience v1.1 46.1, hallucination 4.3% (lowest rated); HLE-Diamond 56.7; `low`/`medium`/`high`. Rule GM1 only |
| 18 | Gemini 3.8 Flash | 41 (High) | 20 | 1.24 | 31 (n/p) | — | — | D | Dominated (E10); not offered on Go |
| 19 | **Kimi K3.1 Pro** | n/p | 67 | n/p | 47 (3.68) | 60 | n/p | **P** | `kimi-k3.1-pro`, 0-day, not trained on, 1M, takes images; `low`/`high`/`max` (default `max`). TB 4.0 67 (AA) / 63.6 (Vals); Arena Agent 3.95 ±1.11 at USD 1.13 (13 Nov). A1-OC only |
| 20 | **Qwen4 Max** | n/p | 48 | n/p | 43 (3.27) | 15 | 29 | **P** | `qwen4-max`, on Go 16 Nov, 0-day, not trained on, 1M, text+image+video; AA v5 43 (rung n/p; Arena xHigh), TB 4.0 48.5 / Vals 48.48; Arena 7.46 ±1.34 at USD 1.46 (13 Nov). Dominates Qwen3.8 Max; `low`/`high`/`xhigh` → `xhigh` |
| 21 | **Hy4** | n/p | 37 | n/p | 35 (1.03) | 60 | 150 | **B** | `hy4`, on Go 4 Nov, 0-day, not trained on, 1M, text+image; `none`/`high` → `high`. AA v5 35 @ USD 1.03 at its only rung `high` (Step 5), TB 4.0 37.4 / Vals 39.39, FrontierCode-AA 2.0 31.2; Arena 5.67 ±1.25 at USD 0.55 (13 Nov) — leads the routable tier on all three coding anchors |
| 22 | **GLM-5.4** | n/p | n/p | n/p | 42 (5.08) | 15 | n/p | **P** | `glm-5.4`, on Go 3 Dec, 1M, text+image; `low`/`high`/`max` → `max`. AA v5 42 at `max`, TB 4.1 46.5; no Arena row, privacy n/p; share 8–20%. Never emitted |
| 23 | **MiniMax M4** | n/p | n/p | n/p | 47 (1.74) | 15 | n/p | **P** | `minimax-m4`, on Go 3 Dec, 1M, text+image; `low` … `max`. AA v5 47 (`max` only), TB 4.1 56.1; no Arena row, privacy n/p; share 2.0–5.3% (the Arena row decides). Never emitted |

<!-- rule:VR1 -->
**VR1 · value-ratio selection.** Candidates are the rated Go models that pass the Step 1 gates and whose share of the shared monthly allowance — `100 ÷ tasks_mo` — is at or below the 2% ceiling; a model above the ceiling or with no `tasks_mo` is never `#1` or `#2` and keeps only its A1-OC escalation role (Argon keeps GM1). `share_eff = max(share, 0.40)` (a model buying 250+ tasks a month is not allowance-bound). `perf` = the mean, over the row's anchors that rate the model, of its score ÷ the best candidate's on that anchor (Elo rows GDPval-AA / AA-Briefcase: `2 ÷ (1 + 10^((best−m)/400))`; lower-better rows best ÷ score; Arena Agent and the Omniscience INDEX, v1 and v1.1, never feed perf; versions never mix). `E = perf ÷ share_eff`; a candidate is eligible only at `F`% of the best candidate's perf — `F = 50` in the left column (`D ≤ 2 ∧ R ≤ 2`), `70` in the right (`D = 3` or `R = 3`) — and takes `#1` only if rated on at least `min(N_row, 2)` of the row's anchors (it may still take `#2`). Sorted by E, the top two are tied when `E1 ÷ E2 < 1.5`: the right column takes the higher perf, the left the lower `share_eff` (equal `share_eff`: the higher E stays first); otherwise the higher E wins; `#2` = the same test among the rest. Today that makes tier **B** (routable): MiMo-V2.6-Pro, GLM-5.3-Flash, MiMo-V2.6-Flash, DeepSeek V4.1 Flash, Hy4 and GLM-5.3 (share 0.65%); tier **P** (above the ceiling or n/p — A1-OC only): Kimi K3, Kimi K3.1 Pro, Grok 4.7, Qwen3.8 Max, Qwen4 Max, GLM-5.4, MiniMax M4; Gemini 4 Argon where Rule GM1 allows it, and, under NC1, GPT 6 Luna and Muse Spark 1.3 Contributor. Qwen3.8 Flash is unrated — no independent row for the served model — so it is never `#1` or `#2` either.
<!-- /rule:VR1 -->

<!-- rule:FR1 -->
**FR1 · free lane.** A free twin never gets its own pair slot: where its paid twin is already in the pair, one auto line (Step 7 rules 10 and 14) says to use the free twin while the offer lasts — zero allowance, zero retention, free for a limited time with no end date published, context 200k / output 32k — and the paid model when the task exceeds those limits or the offer ends. Zen's proven twins: `opencode/deepseek-v4.1-flash-free` is the paid DeepSeek V4.1 Flash 1017 (same canonical id) and `opencode/mimo-v2.6-flash-free` is MiMo-V2.6-Flash (the user states free models do not draw from the monthly limit). Every other free model is never selected: unmeasured (Hy4 flash Free, its only paid twin unrated; Flint 40B Free; SubQ Savant 1.4 Free, no paid twin), trains on prompts or retains (Beam Contributor, Iceman Contributor Free, Big Pickle, Iceman Free, Seaglass, Tidepool), or NVIDIA trial terms (Nemotron 3.5 free endpoints); Jev 1.13 Free is a decision endpoint. `glm-5.3-flash-free`, `minimax-m3.1-flash-free` and `qwen4-max-free` left Zen (17–18 Nov), and MiniMax M3.1 Flash Free left Go (Go now lists the paid MiniMax M3.1 Flash, USD 20 cap — never selected, no independent row).
<!-- /rule:FR1 -->

<!-- rule:GM1 -->
**GM1 · Gemini slot.** Gemini 4 Argon (`opencode-go/gemini-4-argon`) is on Go's privacy table as not trained on, with 55-day retention (docs/go, 1 Dec 2026), so the confidential default eliminates it like the 30-day models and only Rule NC1 returns it to the pool; its monthly limit, USD 15 (Go console, 3 Dec 2026), is a weight on the shared allowance (CAP1): a request draws about 23× a MiMo-V2.6-Pro one and the whole allowance spent on Argon buys about 11 real agent tasks, so it never takes a slot at `D ≤ 2` with `R ≤ 2`. With NC1 stated, in the right-hand column (`D = 3` or `R = 3`) it is `#1`, effort `high`, on `agentic-code`, `terminal-tool`, `deep-reasoning`, `research-synthesis`, `workflow-automation` and `science` — the rows where independent evidence puts it above the routable tier — and the row's former `#1` becomes `#2`. With NC1 stated and an OpenCode shortfall at `D = 2` with `R ≤ 2` it is `#2` on the same rows (Rule A1-OC); at `D = 3` or `R = 3` it is already `#1`. If it errors or is overloaded, run the row's other model.
<!-- /rule:GM1 -->

Rows 12–16, 18, 20, 22 and 23 are rated but
never emitted; tier **P** only through A1-OC (which names no row-20, 22 or 23 model) — if a task already runs on one, name the routable model that replaces it. DeepSeek's zero-retention agreement is **renewed monthly (valid
through 31 Dec 2026)**. **Never selected** (legacy, preview, unmeasured or free-and-unmeasured): GPT 5.6 Luna,
GLM-5.2, MiMo-V2.5 (+ Pro, Free), Muse Spark 1.2, MiniMax M3.1 Flash, Hy4 Preview,
LongCat-2.0, LongCat-2.5, Hy3, Step 5, Hy4 flash, Beam Free, Beam Contributor, Iceman Contributor Free, LongCat 2.5 Free, Hy4 flash Free, SubQ Savant 1.4 Free,
Big Pickle, Tidepool Alpha Free, Seaglass Alpha Free, Iceman Free, Flint 40B Free, Jev 1.13, Nemotron 3.5 Lightning / 3.5 Super VL
Free (caps, regions and the models that left Go: `opencode-benchmarks.md` §29.3). Model ids: `opencode-go/<id>` (Zen free
twins `opencode/<id>`).

---

## Effort levels

### Claude

| Level | What it does |
|---|---|
| `low` | Short, well-scoped work that needs no intelligence |
| `medium` | Cost-sensitive work. **API default** on Opus 5.5 and Haiku 5.5; the **Claude Code and apps default** on Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 |
| `high` | **API default** on Fable 5.2 and Sonnet 5.5 |
| `xhigh` | Deeper reasoning. 30 min+ agentic/coding work |
| `max` | Deepest reasoning. Over-thinking risk. Only through Rule M1 |
| `ultracode` | **Not a level.** A Claude Code toggle: plans a dynamic workflow for every substantive task, at whatever effort the session runs. Written as a flag after the effort |

1. **`ultracode` is a Claude Code toggle, not a model effort level** (independent of effort since
   v2.1.284): it needs dynamic workflows on and a model with `xhigh`, and is **session-wide**, so
   limits drain faster. A single task can use the prompt keyword `ultracode:` instead. Only `--effort ultracode` also sets `xhigh`.
2. **Haiku 5.5 has effort** (`low`…`max`; thinking always on in Claude Code). The router writes only
   `low` or `medium` (Rule E8).
3. Effort is a behavioural signal, not a token budget. Defaults differ by surface (API: Fable 5.2 and
   Sonnet 5.5 `high`, Opus 5.5 and Haiku 5.5 `medium`; Claude Code: `medium` on all four) and Sonnet 5.5's
   rungs are recalibrated, so the written effort is always explicit. Anthropic's Sonnet 5.5 start
   points: `medium` for well-specified agentic coding, `high` for harder or longer work.
4. **Effort is not the primary quality dial.** A stronger model at a lower rung often beats a weaker
   model at a higher one on quality *and* quota — Rules E1–E3.

### OpenCode Go

OpenCode shows only the effort **variants its model catalogue (Go's `/v1/models` endpoint, read
17 Nov 2026, and the models.dev `opencode-go` entries) lists for each model** — and they differ:

| Model | Variants OpenCode offers | Emit |
|---|---|---|
| DeepSeek V4.1 Flash | `low` · `high` · `max` | `D ≤ 1` `low` · `D ≥ 2` `max` (`high` is offered, never emitted — E7) |
| GLM-5.3 · GLM-5.3-Flash | `low` · `high` · `max` | `D ≤ 1` `low` · `D ≥ 2` `max` |
| MiMo-V2.6-Pro · MiMo-V2.6-Flash | **none** — thinking is always on | `default` |
| Kimi K3 | `max` only | `max` |
| Kimi K3.1 Pro | `low` · `high` · `max` (default `max`) | `max` (the rung Arena measured; A1-OC only) |
| Grok 4.7 | `low` · `medium` · `high` · `xhigh` | `xhigh` (the rung AA measured) |
| Qwen3.8 Flash · Qwen3.8 Max | `low` · `medium` · `xhigh` (+ toggle, token budget) | `xhigh` (the API default; Qwen3.8 Flash is never selected — unrated) |
| GPT 6 Luna | `none` … `max` | `low` (latency row only) |
| Muse Spark 1.3 Contributor | `minimal` … `xhigh` | `xhigh` (NC1 only) |
| Claude Haiku 5.5 | `low` … `max` | never emitted (Rule E9) |
| MiniMax M3.1 Flash · MiniMax M4 | `low` … `max` | never emitted (never selected · tier P) |
| Hy4 | `none` · `high` | `high` (its only reasoning rung) |
| GLM-5.4 | `low` · `high` · `max` (default `max`) | never emitted (tier P) |
| Qwen4 Max | `low` · `high` · `xhigh` (+ toggle, token budget) | `xhigh` (rung n/p; Arena xHigh) |
| Gemini 4 Argon | `low` · `medium` · `high` (`max` → HTTP 400) | `high` (the rung the GM1 figures rest on) |
| Gemini 3.8 Flash | — | never emitted (Rule E10) |

`medium` and `xhigh` are **rejected** on the `low`/`high`/`max` models, and `max` does not
exist on Grok or Qwen — never write a rung the model does not list. OpenCode cycles
variants with `variant_cycle`. **Never interpolate a rung between two measured ones.**

---

## Step 0 — Prompt quality gate

**Do not skip.** If any check is "yes", emit the blocked form below — no model,
no badge, no `Evidence:` line.

1. **A rule stated by example but not generalised?** "For instance if X then Y"
   with no formula or threshold. *("500 of 1000 units land the same day" — 50%,
   a fixed 500, or an hour cutoff?)*
2. **Would a wrong assumption silently produce a wrong result?** Code runs
   without error but systematically miscalculates on real data.
3. **Is the target concrete?** "We'll do it like this in the system" doesn't say
   which query/service/table/file.
4. **Do two plausible but different implementations come out of the same
   prompt?** *("delete inactive users" — `is_active` flag, or no login for N
   days? Different delete sets.)*

<!-- rule:S0 -->
**S0 · blocked output.** A prompt blocked at Step 0 emits exactly one line, a `Clarify:` line naming the missing information as a question, and no `Claude:`, `Antigravity:`, `OpenCode:`, `Evidence:` or badge line at all.
<!-- /rule:S0 -->

```
Clarify: <the specific thing that is missing, as a question>
```


Counter-example (do **not** block): "Add a `deleted_at` column and implement
soft-delete instead of `DELETE`" — rule complete, one interpretation, concrete
scope → go to Step 1.

---

## Step 1 — Hard gates

**Hard constraints, never weighted scores.** Capability limits, safety and
availability do not trade against efficiency.

- **Deciding gate:** fixes **which model**, bypasses Step 4 model selection.
  Does **not** bypass the effort/`ultracode` check, and does not bypass Step 6.
- **Eliminating gate:** removes one candidate; scoring runs among the rest.

### Claude arm

| Condition | Kind | Result |
|---|---|---|
| Sub-second latency **or** high-volume classification/parsing (at `D ≤ 1`) | Deciding | **Haiku 5.5**, effort `low`. Stop (Rule H2 overrides it after a Haiku shortfall) |
| **Offensive security:** exploit generation, penetration testing, binary-based vulnerability scanning | Deciding | **Opus 4.8**, effort floor `xhigh` (W/duration can still add `ultracode`) — with Cyber Verification Program access, **Mythos 5.2** |
| **Biology-adjacent R&D:** genomics, protein/chemistry-heavy pipeline, bio-CTF | Deciding | **Fable 5.2**, effort `high` (fixed; the D table does not raise it) — Anthropic's vendor-reported table has Fable 5.2 at `high` matching Opus 5.5 at `max` on FrontierCode 2.0, and Fable draws on a separate weekly limit. With Life Sciences Verification Program access (a verified organisation), **Mythos 5.2**. Fable 5.2's biology classifiers can block research tasks: on the first flagged request Claude Code moves the session to Opus 5, and later flagged requests are refused there. Opus 5.5 runs the same classifiers, with the same fallback |
| **1000+ files / whole-codebase scale** | Deciding | **Fable 5.2**, effort ← D (the D=3 rung is `xhigh`; `max` only under M1; `ultracode` as a flag when the session runs over 30 minutes) — this is a scale gate, not a classifier carve-out, so a mechanical 1000-file rename stays at its own D rung |

### OpenCode arm

| Condition | Kind | Result |
|---|---|---|
| **Offensive security** (same definitions) | Deciding | **"use Claude"** — the only open-model offensive evidence is vendor-reported (Z.ai's GLM-5.3 ExploitBench 54.4 vs Kimi K3 32.2, no independent row) and no pool model's safeguards are verified. No OpenCode models on the line |
| **Biology-adjacent R&D** | Deciding | **"unverified — use Claude"**, no model |
| **Computer-use (GUI driving)** | Deciding | **"unverified — use Claude"** — no independent OSWorld row exists for any pool model (Haiku 5.5's 72.4 is Anthropic's own, on Claude's harness) |
| **Claude-only tool gate** (TG1) | Deciding | **"use Claude"** — Claude-only means; no models even after a shortfall |
| Context > 500k tokens | Eliminating | **Grok 4.7 removed** |
| Task needs **image input** | Eliminating | **GLM-5.3 removed** (text-only) |
| Task is **factual recall / research-synthesis** | Eliminating | **DeepSeek V4.1 Flash and Hy4 removed** — a conservative gate that stays. AA-Omniscience v1.1 (11 Nov 2026, no interval): the served 1017 revision hallucinates 64.1% at `max` (61.2% at `high`) against MiMo-V2.6-Pro 60.2% and GLM-5.3-Flash 38.3%; Hy4 89.1% at `high`, the pool's worst |
| Work is **confidential** — the default for this user (company code, data, plans) | Eliminating | **Muse Spark 1.3 Contributor removed** (trains on prompts); **Grok 4.7, GPT 6 Luna and Gemini 4 Argon removed** (30-day retention for the first two, as is Claude Haiku 5.5's; Gemini 4 Argon 55 days — docs/go, 1 Dec 2026; every other Go model is 0-day). Lifted only by Rule NC1 (Grok 4.7 stays above the ceiling — VR1) |
| Sub-second latency / high-volume bulk (one labelling or parsing job applied to hundreds of items — redoing such a batch included) | Deciding | **DeepSeek V4.1 Flash #1 · MiMo-V2.6-Flash #2** (NC1: **GPT 6 Luna** #2), effort `low` |

<!-- rule:TG1 -->
**TG1 · Claude-only tool gate.** Fires when the work itself must run on Claude-only means, not merely be about Claude: (a) launching, testing or comparing **on** a Claude model Go does not serve — Sonnet 5.5, Opus 5.5, Opus 4.8, Fable 5.2, Mythos 5.2 (Go serves Claude Haiku 5.5 only, 19 Nov) — e.g. fresh Claude subagents through the Agent tool or a cold eval run on them; or (b) a Claude Code-only mechanism the user names as the tool (Agent-tool fan-out, `ultracode` runs, `/ultrareview`, preview-tool screenshots). Either gate (computer-use, or this one) fires when any phase needs its means — even a small sub-phase, such as driving the app with preview tools and reading screenshots; it need not be the dominant tag. Writing or debugging a file *about* Claude (a SKILL.md, a prompt, an SDK integration that runs elsewhere), asking which model, or Claude as topic do **not** fire it. Then: `OpenCode: use Claude — <reason, ≤ 25 words>`, no models even after a shortfall (A1-OC); the Claude line scores normally and takes the badge.
<!-- /rule:TG1 -->

<!-- rule:NC1 -->
**NC1 · non-confidential unlock.** Only when the user says the work is non-confidential or personal: Gemini 4 Argon returns to the pool (55-day retention is accepted), GPT 6 Luna stays in the pool (30-day retention is accepted), and Muse Spark 1.3 Contributor returns with its USD 60 cap — but VR1 keeps all three out of the pairs on data (Muse has no Omniscience v1.1 row and the pool orders on v1.1; Grok 4.7 stays above the ceiling and does not return). Except in the right-hand column, where Argon (GM1) is already `#1` and the row's former `#1` stays `#2`. Never infer non-confidentiality from the prompt's tone.
<!-- /rule:NC1 -->

### Antigravity arm

<!-- rule:AG1 -->
**AG1 · Antigravity line.** The router only recommends, so the Antigravity line never reads as if the prompt cannot run there: it always names the arm's best model and rung — the AG2 pick for the prompt's row, depth and rung rules (no capability row, as in offensive security: the `anything else` cell). One exception, **TG1** (the work needs Claude-only means Antigravity cannot start, e.g. fresh Claude subagents through the Agent tool): `Antigravity: use Claude — <reason, ≤ 20 words>`. Every other former decline prints the pick plus ` — not recommended: <true reason, ≤ 12 words>`: offensive security, biology-adjacent R&D, computer-use and `AG-OPT` `unconfirmed` say `no verified evidence`; `latency-volume` (no first-token row) and a context over 512k name the limit (Neon's 512k in-harness cap; Carbon's and Hydrogen's are n/p). Google uses Antigravity interactions to improve its products and its staff may read them (Terms §5; opt-out in Settings), so confidential work — the default — is not recommended **while `AG-OPT` is `unconfirmed`**; `AG-OPT: confirmed` (the user says data use is switched off — the shipped value) or Rule NC1 lifts it; never infer either from tone. A line marked not recommended cannot take the badge and leaves the CF1 comparison like a declining arm.
<!-- /rule:AG1 -->

AG-OPT: confirmed

> **Defensive security work does not trigger the offensive gate — on either arm,
> at any scale.** "Audit this code for vulnerabilities", "find open ports",
> "audit 180 services for auth-bypass bugs (no exploits)" → normal scoring. Only
> exploit / PoC *generation* is gated.
>
> **Frontier-scale gate — one signal only: the file count (1000+).** 100–999
> files does **not** gate; that is `W=3` under normal scoring. It gates the
> **Claude arm only**; the OpenCode arm scores 1000+ files normally (every pool
> window is ≤ 1M, so check the context gate above).
>
> **Stated access does not penalise a candidate.** An access tier decides
> whether a candidate *exists*, not whether it wins. Once the user says they
> have Cyber Verification Program or Life Sciences Verification Program access, compare
> Mythos 5.2 on capability like any other — Step 6 runs normally.

---

## Step 2 — Task capability profile

**Name the capabilities the task actually needs before scoring scope.** A
benchmark only counts for a task whose capability it measures: a pure maths
problem gives SWE-bench and Terminal-Bench a weight of **zero**.

Pick the **one or two dominant** tags. They drive Step 5's evidence lookup and
Step 6's badge — and **only these tags** may bring evidence into the badge
decision (Rule B1).

| Capability tag | Prompt signals | Evidence anchor |
|---|---|---|
| **agentic-code** | multi-file implementation, refactor, migration, feature build, debug-and-fix across files | AA Terminal-Bench 4.0 · FrontierCode-AA 2.0 · DeepSWE v1.1 · Agent Arena |
| **terminal-tool** | terminal/CLI work, build & test loops, tool orchestration, long-horizon execution | AA Terminal-Bench 4.0 |
| **deep-reasoning** | **architecture from scratch**, algorithm design, mathematics/formal proof, tool-less analysis, adversarial correctness hunting | AA HLE-Diamond · CritPt v2 · ARC-AGI-2 |
| **knowledge-work** | produce a finished document / spreadsheet / deck / memo / filing | GDPval-AA v2.1 · AA-Briefcase · AA-AnalystAgent · Harvey LAB |
| **research-synthesis** | multi-source research, web search, reconciling conflicting sources | AA-Omniscience v1.1 index |
| **long-context** | read a large corpus, map/summarise across hundreds of pages or a whole repo | AA-LCR v1.1 · MLCR-AA + the context-window spec |
| **computer-use** | drive a browser or desktop GUI, click through an app, screenshots | OSWorld (⚠️ version + scoring mode) — gated on the OpenCode arm |
| **science** | genomics, chemistry, physics, research engineering, lab pipelines | Terminal-Bench-Science 0.1 · CritPt v2 · HLE-Diamond · SciCode (under review) |
| **workflow-automation** | wire up business workflows, integrations, multi-tool orchestration | AutomationBench-AA · Zapier 1.5.3 pass^5 · ITBench · EnterpriseOps-Gym |
| **doc-data-understanding** | scanned documents, PDFs, charts, tables, multimodal extraction | AA GDP.pdf (one independent row) |
| **parallel-independent** | 3+ targets or strands that proceed unaware of each other and merge at the end | *no product mechanism on either arm now* |
| **orchestration** | three or more distinct phases in one session (Rule O1) | *product mechanism:* `ultracode` (Claude) |
| **latency-volume** | an explicit **first-token requirement**: sub-second, real-time, autocomplete, voice, "while the user waits". Bulk labelling or parsing that nobody waits on is **not** this tag — it has no dominant tag and falls to the `D ≤ 1` price tie-break | first-token time (DeepSeek V4.1 Flash: 1.1 s on the earlier revision; the served 1017 revision shows 49.4 s to the first answer token, a different measure — reasoning counts; none for Haiku 5.5) |
| **instruction-following** | rigid format/schema compliance | never dominant on its own |

> Cybersecurity: **offensive** is a Step 1 gate. **Defensive** hunting is
> `deep-reasoning` (adversarial correctness) plus whichever of `agentic-code` /
> `terminal-tool` the scale demands. A workflow design whose decisions are
> conflict resolution and rollback is `workflow-automation` alone; add
> `deep-reasoning` only for a proof, a new algorithm or a derivation.
> Building software that reconciles conflicting requirements across modules is `agentic-code` alone.
>
> `parallel-independent` is **inert** (neither arm has a mechanism for it): route by the underlying tag.
>
> `orchestration` is a tag only when **O1** fires; UC1's *width* limb (`W=3 ∧ D≥2`) is breadth, not phase sequencing.
>
> **AA anchors after Index v5 (27 Oct 2026).** Every figure is AA Index v4.3.2 or a single benchmark row; versions never mix. *Comparable:* Terminal-Bench 4.0, AA-Briefcase v1.1, GDP.pdf, AutomationBench-AA (kept in Index), GDPval-AA v2.1, AA-LCR v1.1, SciCode (**under review** — backs no clean cell). *Replaced (never mix old/new):* HLE → HLE-Diamond, CritPt → CritPt v2 (hard), AA-Omniscience v1 → v1.1, MLCR-AA ("Updated"). Arena Agent is relative to day's average (never mix dates). Table: `opencode-benchmarks.md` §14.

---

## Step 3 — Score scope and stakes on four axes, 0–3

**Ask the diagnostic first, then place the level. When in doubt, round down.**

### R — Risk / irreversibility

*If the output is wrong: minutes or days to fix? Automatic rollback? How many
users/systems? Money/health/legal?*

`0` Throwaway — no loss even if unused · `1` Used but a human reviews and
approves (PR, draft email) · `2` Goes to a real system but reversible
(feature-flagged deploy, reversible migration, isolated operational value) ·
`3` No way back or disproportionately costly — data loss, irreversible
migration, outbound message/payment, central shared-core decision,
medical/legal/financial advice, live user data

> **First separate: a codebase change, or a live/operational value?** A normal
> source-code change is **R=1 by default** — PR review + deploy. R=2/R=3 only
> kick in when the prompt points at a value that goes live **without** code
> review: prod config, live admin panel, feature-flag toggle, DB setting.
> - **"Architectural decision" alone ≠ R=3.** Rollable service-by-service →
>   **R=2**. R=3 only when (a) no real rollback, or (b) a **central/shared** core
>   the whole system depends on (e.g. "design the auth architecture for 200 services from scratch" → R=3).
> - **Decompose → module or service?** "modules" = internal refactor → **R=2**.
>   "separate **services/processes**" → **R=3**.
> - **"One-line config" alone ≠ R=2.** Blast radius, not line length. A line
>   governing **system-wide** behaviour (retry count, timeout, pool size) → R=3.
> - **A schema / DB migration is R=2 even when trivially specified.** "Add a
>   `last_login_at` column, nullable" is `D=0` **and** `R=2`.

### D — Depth

*Known pattern, or thought out from scratch? How many approaches is a choice
being made between?*

| Level | Coding | Writing/analysis | Research | Data |
|---|---|---|---|---|
| `0` | Pattern match, known constant; **fully-specified additive schema change** | One-sentence answer **or** pure form/tone change | Single-source lookup | Reading a single number |
| `1` | Standard pattern (CRUD, known bug shape); schema change with a choice | Simple summary/draft | Single-source summary | Simple filter/aggregation |
| `2` | Multi-step but well-documented feature | Multi-source synthesis report | Multi-source synthesis | Statistical inference |
| `3` | Design from scratch, concurrency, algorithmic complexity, conflicting constraints; **adversarial security-vulnerability hunting** | Original argument, reconciling conflicting sources | New hypothesis/framework | Modelling, causal inference |

> - **"Well-documented" alone ≠ D=2.** How many **independent design decisions**
>   are left to the implementer? One reasonable approach → **D=1**. A standard
>   pattern applied once — "add cursor-based pagination to this API", "add a
>   `--dry-run` flag" — is **D=1** even though it touches a few call sites.
> - **Mechanical enumeration = D=1**, not D=3.

<!-- rule:D3DIAG -->
**D3DIAG · diagnosis.** The coding column is written for building, so debugging scores on its own test: bounded diagnosis is `D=2`, and adversarial diagnosis is `D=3` when at least two of these hold — the root cause is non-local or depends on timing or ordering; reproduction is intermittent or environment-dependent; several plausible causes must be ruled out by constructing competing hypotheses; a local-looking fix could mask a deeper invariant violation. Diagnosis that bisects, reproduces or runs the system drives the artefact and stays on the flagship list; only diagnosis read from code, logs or a write-up alone is analysis. An adversarial `D = 3` diagnosis carries `deep-reasoning` as a dominant tag, with `terminal-tool` when the diagnosis bisects, reproduces or runs the system without changing code, `agentic-code` only when it also edits code across files; the `D = 3` deep-reasoning cell then decides the badge. A diagnosis that only reproduces an environment-dependent failure and fixes it, with no competing hypotheses or invariant risk, is `terminal-tool` alone; add `deep-reasoning` only when hypotheses must be ruled out or proved.
<!-- /rule:D3DIAG -->

> **`D=2` — bounded diagnosis.** The symptom is local, the failure is loud and
> reproducible on demand, the candidate-cause space is small, and ordinary
> tracing or bisection settles it. *"This endpoint 500s on every call since the
> last deploy — find out why."*
>
> **`D=3` — adversarial diagnosis.** *"It flakes in prod sometimes."* *"Passes
> locally, fails only on the CI runner — reproduce it inside the container."*
> *"Two engines disagree on 1 in 400 orders."*
>
> **Not every bug is `D=3`**, and "it only fails in CI" is not on its own
> enough — it is enough *with* a second marker, which is usually the difficulty
> of reproducing it.
>
> A careful **domain-correctness audit** of well-specified scientific or
> business logic is **D=2** — "audit this pipeline's variant-calling logic" is
> D=2, not D=3. So is running a **defined process with bounded reactive
> handling** — "drive the 14-step month-end close and resolve any validation
> errors it raises" is D=2, not D=1: the reactive error-resolution is judgement
> the fixed steps are not.
>
> **Adversarial correctness beyond debugging is also `D=3`.** Hunting for a
> **silent failure in a coupled system** — silent data loss or corruption, a
> race, conflicting contract clauses — is the same D=3 as security-vuln hunting.
> "Check these migration scripts for anything that silently loses or corrupts
> data" is D=3: the failure is invisible and the system is coupled.

### W — Width

*How many files/documents/units read or changed?*

`0` Single file · `1` 2–5 files, one module · `2` **6–99 files/units** ·
`3` **100+ files/units**

> **The W=2 / W=3 threshold is numeric — 100.** "60 microservices" → W=2.
> "Unaware of each other" phrasing doesn't change the count.
>
> **W counts what you act on, not what you read.** A large corpus you read to
> produce one deliverable is **C**, not W: "read 900 pages of filings and write
> one memo" is `C=3, W≤1` (one memo out), not `W=3`. W=3 needs 100+ files you
> change, or 100+ units each needing their own judgement (a 180-service audit).

### C — Context synthesis

`0` Self-sufficient · `1` A few small files · `2` A medium codebase/docs ·
`3` A large corpus (hundreds of pages, a huge codebase, a long chat history)

---

## Step 4 — Candidate model × effort, per arm

Model selection is by **intelligence need** (D, C) and the capability profile —
risk does not raise the model, it raises human oversight.

### Claude

**Model** ← `max(D, C)`. **The flagship is a candidate only when `D=3`** —
`C=3` alone (large but shallow synthesis) stays mid-tier.

<!-- rule:H1 -->
**H1 · Haiku 5.5.** Haiku 5.5 is the Claude pick when `R ≤ 1` and `C ≤ 1` and the dominant capability is not `research-synthesis` and one of these holds: `D = 0` and `W = 0`; or `D = 1` and `W ≤ 1` and the dominant capability is `instruction-following`, `latency-volume`, or none of the tags fits (a summary, a reformat, a translation, a label, a rewrite or an answer from text the user provides). Effort is `low` at `D = 0` and `medium` at `D = 1`, never higher.
<!-- /rule:H1 -->

> The exclusions are where Haiku 5.5 trails Sonnet 5.5 (High) widely — Terminal-Bench 22 vs 44, AutomationBench 34 vs 59, GDPval-AA 1420 vs 1551, AA-Omniscience 6 vs 21. Reading comprehension is a tie (AA-LCR 77 vs 78), so summaries, labels and rewrites stay on Haiku.

| Condition | Model |
|---|---|
| Rule H1 holds | **Haiku 5.5** |
| Above not met, `max(D,C) ≤ 2` | Sonnet 5.5 |
| `max(D,C) = 3`, `D<3` (C triggered it) | **Sonnet 5.5** — large context, shallow reasoning |
| `max(D,C) = 3`, `D=3` | **Opus 5.5** if the dominant capability is on the **flagship list**. **Otherwise Sonnet 5.5** |

> **The flagship list** (`D=3` only): `agentic-code` · `terminal-tool` ·
> `deep-reasoning` · `science` · `computer-use` · `workflow-automation` — **and
> only where the task builds, changes or drives the artefact** (a bisect or a reproduction run drives it)**.**
>
> **Reading, reviewing, auditing or answering-from-code is analysis and stays
> mid-tier, at any scale.** A 180-service defensive audit and a single-file JWT
> review get the *same Claude tier* (Sonnet 5.5) — scale changes `W`, and
> therefore `ultracode`, not the tier.

**Effort ← D** (Claude):

| D | Effort |
|---|---|
| 0 | `low` · 1 `medium` · 2 `high` · 3 `xhigh` |

<!-- rule:SX1 -->
**SX1 · Sonnet 5.5 `xhigh` at `D = 2` on three rows.** When the dominant capability is `agentic-code`, `terminal-tool` or `workflow-automation` (either tag, if two are dominant) and `D = 2`, the Sonnet 5.5 line is written at `xhigh`, not `high`. Every other tag at `D = 2` stays `high`; `D ≤ 1`, `D = 3`, Haiku 5.5 and Opus rules stay as they are (`max` still only through M1).
<!-- /rule:SX1 -->

<!-- rule:M1 -->
**M1 · `max`.** Emit `max` only when `D = 3` and `R = 3` and the model is a flagship (Opus 5.5 / Opus 4.8 / Fable 5.2 / Mythos 5.2) and the difficulty is one indivisible novel-design or formal decision. Otherwise `xhigh`.
<!-- /rule:M1 -->


**Escalation — a model change, never an effort change.** The user says the work
is critical, must not be under-resourced, or that an earlier run fell short →
**Sonnet 5.5 → Opus 5.5**, same rung. Do *not* crank the mid tier instead: Rule E1
shows its top rung is dominated by the next tier's ordinary rung on quality *and*
quota.

<!-- rule:H2 -->
**H2 · Haiku escalation.** When the user says an earlier Haiku 5.5 run fell short, or asks for more care on work H1 would give Haiku, the Claude line becomes Sonnet 5.5 at its own `D` rung. Haiku's effort is never raised instead.
<!-- /rule:H2 -->
<!-- rule:A1 -->
**A1 · frontier rung.** Opus 5.5 becomes Fable 5.2 only when the dominant capability is on the flagship list and `A = high`, where `A = high` means the user states that an earlier flagship-tier run at `xhigh` or `max` already fell short. A long or unattended session is not that statement.
<!-- /rule:A1 -->

> Difficulty and duration do not reach the frontier rung, because for Fable 5.2 against Opus 5.5 the evidence is unresolved, not in Opus 5.5's favour. Anthropic's launch table (vendor-reported, each model at its highest-available effort, safeguards on, no harness statement) has Fable 5.2 ahead on every row scored for it except the AA-Briefcase Elo (FrontierCode 2.0 49.1 vs 45.5, FrontierSWE v2 69.9 vs 62.3, HLE with tools 74.2 vs 67.7), and says Fable 5.2 at `high` matches Opus 5.5 at `max` on FrontierCode 2.0 (45.3 vs 45.5) for about half the cost per task (Anthropic's wording; token use). AA's v5 Index has Fable 5.2 `high` at 62 against Opus 5.5 `max` at 59 (AA's 27 Oct text says 58; live data 59.1) — AA publishes no Index interval, so the gap is unresolved — and Vals' Terminal-Bench 4.0 has them level (65.15 and 65.15). Fable 5.2 also draws on a separate weekly Fable limit. So A1 stays as written: only a stated `xhigh`/`max` shortfall moves the Claude line to Fable 5.2.

#### Claude arm modifiers

<!-- rule:O1 -->
**O1 · orchestration load.** `O = high` when the session must run three or more distinct phases, where a phase is a stretch of work that produces a different kind of deliverable and whose output is consumed by a later phase. The phases that count are research, implementation, independent verification, packaging, data or schema migration, documentation that a later phase works from, and triage. The whole edit-run-repair implementation loop is one phase: tests you write for your own change, the repo's own checks run on it (build, lint, CI, an e2e or eval suite, fresh-agent eval runs included) and the docs, README, changelog or mirrored copies that describe it are all inside it.
<!-- /rule:O1 -->

> **What each phase means.** **Research** — establish how something behaves, or
> choose between approaches, *before* the shape of the work is known; finding which
> files to edit is not research. **Implementation** — edit, run the tests and the
> repo's checks, repair, repeat, then write the change up. **Independent
> verification** — a check against something other than the artefact just edited: a
> golden-image or traffic replay, a smoke run against a deployed environment,
> checksums on migrated data. **Packaging** — build an image, publish, ship a
> preview. **Migration** — backfill, seed, migrate data or schema.
> **Documentation** — only when a later phase works from it (a runbook the cutover
> then follows). **Triage** — a run's output turned into a filed finding.
>
> **Two phases is a job with steps in it.** `locate → edit → test → fix` is
> **one** phase however many files it touches and however long it takes; so is
> "port 25 files, run the CI checks, update the README and the CHANGELOG".
> "Work out how the current back-pressure behaves, port it, migrate the
> checkpoint store, replay last week's traffic against it, update the runbook"
> is four.

<!-- rule:UC1 -->
**UC1 · `ultracode`.** Emit `ultracode` when the estimated duration is over 30 minutes and either `O = high` or (`W = 3` and `D >= 2`) and the difficulty is not one indivisible chain. Write it as a flag after the effort, `effort: <level> · ultracode`, where the level is the Effort ← D rung with a floor of `high` and a ceiling of `xhigh`. Never on Haiku 5.5.
<!-- /rule:UC1 -->

> `ultracode` buys **workflow orchestration**. Anthropic's page says a workflow "fits
> best when the task is larger than one agent can hold in context, or when the same
> step needs to run across many items" — the width limb: 100+ units that *each need
> judgement* (a 180-service auth-bypass audit). The O limb is the router's own call
> for workloads that feed each other, kept narrow by O1; no measurement backs it.
> At `D ≤ 1` width buys nothing: 150 files of one rename is `medium`.
>
> Since v2.1.284 `ultracode` no longer forces `xhigh`, so the level is chosen by D
> as usual; `high` is the floor because a 30-minute unattended run is where Sonnet 5.5
> at `low`/`medium` stops to check in. The indivisible-chain guard is **the same test
> M1 uses for `max`**: `max` and `ultracode` are never paired — one indivisible decision
> gains nothing from a fan-out, and `max` under many agents multiplies the overthinking.

#### `opusplan` — plan/execute model split

**Claude Code only.** Overrides the Opus 5.5 branch when all three hold:

1. `max(D,C)=3 ∧ D=3` ∧ the dominant capability is **`deep-reasoning`** — the
   same tag that put the task on Opus 5.5 in the first place. Not
   `workflow-automation`, not `agentic-code`.
2. **Difficulty front-loaded into the plan** — once the plan is done, execution
   repeats a pattern. Opposite (do **not** use): debugging, formal proof,
   new-algorithm design.
   > A concrete target-scope number ("the auth architecture for 200 services")
   > implies the execution phase exists.
3. `W ≥ 2`.

```
Claude: opusplan · plan: <effort> · execute: <effort>
⚠️ Effort does not carry over — after switching to execution mode set it manually with /effort <execute effort>.
```

Plan effort = the flagship result (`xhigh`, or `max` if `R=3` — the plan phase
is novel design, so M1 allows it). Execute effort = the post-plan estimated D
(usually `medium`). The ⚠️ warning is mandatory. The badge, if it lands here,
goes immediately after `Claude:` as usual.

### OpenCode Go — Step 4-OC: pick two models, then efforts

**1.** Step 1 OpenCode gates. **2.** `D ≤ 1` → first row. **3.** Otherwise the
dominant tag's row, left column for `D ≤ 2 ∧ R ≤ 2`, right column for `D = 3` or
`R = 3`. **4.** Rules CAP1, FR1, GM1. **5.** Effort for each (below). Every pair is
**derived by Rule VR1** from `opencode-evidence.json`; when NC1 returns it, Rule GM1 puts Gemini 4 Argon on top of the right-hand column
— the premium five (tier P) are not in this table.

Each row's `#1` / `#2` are the **VR1 selection over the row's independent anchors
(`opencode-evidence.json`)** — perf ÷ share_eff, tie band 1.5
(`scripts/derive_opencode_rows.py` reproduces every cell) — not one benchmark.

| Dominant capability | `R ≤ 2` → `#1` · `#2` | `D = 3` or `R = 3` → `#1` · `#2` | Evidence (independent anchors, VR1) |
|---|---|---|---|
| **any tag, `D ≤ 1`** | DeepSeek V4.1 Flash · GLM-5.3-Flash | same | Price and cap decide (Arena 13 Nov: GLM-5.3-Flash and DeepSeek 1017 lead the Flash tier, MiMo-V2.6-Flash trails); research-synthesis drops DeepSeek and Hy4 (gate) → GLM-5.3-Flash · MiMo-V2.6-Flash |
| `agentic-code` | DeepSeek V4.1 Flash · GLM-5.3-Flash | **DeepSeek V4.1 Flash · GLM-5.3** | VR1 on TB 4.0, Vals TB 4.0, DeepSWE, FrontierSWE, FrontierCode 2.0 (§29); Argon `#1` at `D = 3` / `R = 3` (GM1, NC1 only; TB 4.0 57.1, still behind Claude's 60–64) |
| `terminal-tool` | GLM-5.3-Flash · DeepSeek V4.1 Flash | **GLM-5.3-Flash · GLM-5.3** | VR1 on TB 4.0 (AA and Vals, one version) only (§29); Argon `#1` at `D = 3` / `R = 3` (GM1, NC1 only; TB 4.0 57.1, Opus 59.6) |
| `deep-reasoning` | DeepSeek V4.1 Flash · GLM-5.3-Flash | **Hy4 · DeepSeek V4.1 Flash** | VR1 on HLE-Diamond, CritPt v2 (§29); Argon `#1` at `D = 3` / `R = 3` (GM1, NC1 only); Opus 5.5 leads HLE / CritPt |
| `knowledge-work` | DeepSeek V4.1 Flash · MiMo-V2.6-Flash | same | VR1 on GDPval-AA and AA-Briefcase, `max`-rung figures — `max` is the rung written from `D ≥ 2` (E7) (§29) |
| `workflow-automation` | GLM-5.3-Flash · DeepSeek V4.1 Flash | same | VR1 on AutomationBench-AA, ITBench, EnterpriseOps-Gym (§29); Argon `#1` at `D = 3` / `R = 3` (GM1, NC1 only) |
| `long-context` | GLM-5.3-Flash · DeepSeek V4.1 Flash | same | VR1 on AA-LCR and MLCR-AA (previous version) (§29); Kimi K3 sits above the share ceiling (VR1) |
| `research-synthesis` | GLM-5.3-Flash · MiMo-V2.6-Flash | **GLM-5.3-Flash · GLM-5.3** | Omniscience v1.1 only, versions never mix (§29); **DeepSeek and Hy4 are gated out** (factual recall); Argon `#1` at `D = 3` / `R = 3` (GM1, NC1 only) |
| `science` | DeepSeek V4.1 Flash · GLM-5.3-Flash | **Hy4 · DeepSeek V4.1 Flash** | VR1 on HLE-Diamond, CritPt v2, TB-Science (§29); under NC1 GM1 makes Argon `#1` on the right (it leads every v5.0.2 science anchor), Hy4 → `#2` |
| `doc-data-understanding` | DeepSeek V4.1 Flash · MiMo-V2.6-Flash | same | VR1 on MMMU-Pro and GDP.pdf (§29); both take images; Kimi K3.1 Pro sits above the share ceiling (VR1) |
| `latency-volume` | DeepSeek V4.1 Flash · MiMo-V2.6-Flash | same | 142 tok/s (DeepSeek 1017, AA 11 Nov; the earlier revision streamed 222) / 62 tok/s (MiMo-V2.6-Flash); NC1: GPT 6 Luna as #2 (147 tok/s) |
| `orchestration`, `parallel-independent` | by the *underlying* tag | | `ultracode` lives on the Claude line |
| anything else | DeepSeek V4.1 Flash · GLM-5.3-Flash | same | no row → VR1 on Index v5.0.2: DeepSeek 32.4 (E 2.34) ties GLM-5.3-Flash 27.7 (E 2.00) — lower share_eff left, higher perf right |

**Two dominant tags:** `#1` from the row whose tag decided the badge (if both cells fell
to efficiency, PO1); `#2` = the other row's `#1` (its `#2` if that is the same model); with Argon at `#1` (GM1, NC1), PO1 picks `#2`.

<!-- rule:PO1 -->
**PO1 · pair order.** Each row's pair and its order come from Rule VR1, derived in `scripts/derive_opencode_rows.py`. With two dominant tags, `#1` comes from the row whose tag decided the badge (if both rows' cells are ties, the more cap-efficient of the two rows' `#1`s goes first); `#2` = the other row's `#1` (its `#2` if that is the same model). With two dominant tags and Argon at `#1` (GM1, NC1), `#2` is the more cap-efficient of the two rows' former `#1`s, whichever row decided the badge. Cap-efficient means the higher raw `tasks/mo`, never the floored `share_eff`. This orders the pair only — the badge follows CF1.
<!-- /rule:PO1 -->

<!-- rule:CAP1 -->
**CAP1 · shared allowance.** Go's paid models share one allowance, counted over 5-hour, weekly and monthly windows; a model's monthly limit is its weight on it. The USD 15 budget models (MiMo-V2.6-Pro, GPT 6 Luna) are kept for `D ≥ 2`; `D ≤ 1` goes to the USD 60–100 Flash tier (`latency-volume` exempt). Switching paid models never gets past a Go limit: when the user says one is reached or near, keep the pair, say in `Evidence:` that the allowance is shared, and name what helps — a Zen free twin (FR1), Extra Usage (paid from credit) or the Claude line. The OpenCode arm leaves the badge comparison (Rule CF1 b).
<!-- /rule:CAP1 -->

<!-- rule:A1-OC -->
**A1-OC · escalation rung.** When the user states that an earlier OpenCode run fell short, `#2` becomes the premium model with the best consensus for the dominant capability — **GLM-5.3** for `agentic-code`, `terminal-tool`, `workflow-automation` and `research-synthesis` (on the `agentic-code` and `research-synthesis` right-hand columns GLM-5.3 already sits in the pair, so it stays: no other premium model is named for that family, and the badge follows the sentence below); **Kimi K3.1 Pro** for `deep-reasoning`, `science`, `long-context` and `doc-data-understanding` (Kimi K3 has no AA v5 row, so there is no same-version comparison and `Evidence:` says `low-confidence`); **Qwen3.8 Max** for `knowledge-work` — except that under NC1 **Gemini 4 Argon** takes `#2` on the GM1 rows at `D = 2` with `R ≤ 2` (otherwise, and at `D = 3` or `R = 3` under NC1 where it is already `#1`, `#2` stays the premium model of the tag), and **Grok 4.7** comes in elsewhere when the work is non-confidential (NC1) — and `Evidence:` names its cost (share of the monthly allowance per real agent task: about 10% for Kimi K3 and Qwen3.8 Max, Grok about 25%, Argon about 9%; Kimi K3.1 Pro n/p). After a shortfall at `D ≥ 2` on `agentic-code`, `terminal-tool`, `deep-reasoning` or `knowledge-work` a cell whose first arm is OpenCode moves its badge to Claude — whatever the task's own depth; where Antigravity or Claude already leads, the shortfall changes nothing — and `Evidence:` carries no `low-confidence`, because the earlier run already showed the task is harder than the OpenCode pair handles; at `D = 3` also say the Claude line is stronger.
<!-- /rule:A1-OC -->


#### OpenCode Go — effort for each model

Use the variants table under *Effort levels*. **DeepSeek V4.1 Flash, GLM-5.3 and
GLM-5.3-Flash: `D ≤ 1` `low` · `D ≥ 2` `max`.** Every other model
has one rung to write (Gemini 4 Argon: `high`).

### Antigravity — Step 4-AG

<!-- rule:AG2 -->
**AG2 · Antigravity line.** One Gemini model, one rung, matching the Claude line's depth classes (AA Index v5.0.2, 8 Dec 2026: Hydrogen `xhigh` 54 ~ Sonnet 5.5 `xhigh` 55; Carbon `high` 60 and Neon `xhigh` 62 ~ Opus 5.5 `xhigh` 59). `D ≤ 1`: **Hydrogen** `low` (Haiku-class has no AA `low` row; `D ≤ 1` follows the depth rule without a capability comparison, with Hydrogen `low` AA Index 26.9 unused by CF1). `D = 2`: **Hydrogen** `high`. `D = 3`: the best of **Carbon** `high` and **Neon** `xhigh` by perf (as in CF1) over the row's anchors at those rungs; within the 1.05 band the cheaper model by Google's list price wins: Hydrogen (USD 1.50 / USD 7.50 per 1M tokens), then Neon (USD 3 / USD 15), then Carbon (USD 4 / USD 20); list prices are only the cost-order signal, Antigravity meters work done, not tokens. `scripts/derive_antigravity_rows.py` derives each cell. The picker also lists Opus 5.5 and Sonnet 5.5, but their rungs have no verified mapping to AA's and that bucket drains fast, so the arm never writes a Claude model. Quota shows as percentages only, so no share is computed. Two dominant tags: the row that decided the badge.
<!-- /rule:AG2 -->

`D ≤ 1`, any tag: **Hydrogen** `low`. `orchestration` and `parallel-independent`: the underlying tag.

| Dominant capability | `D = 2` · `high` | `D = 3` · top rung |
|---|---|---|
| `agentic-code` | Hydrogen | Neon |
| `terminal-tool` | Hydrogen | Neon |
| `deep-reasoning` | Hydrogen | Neon |
| `knowledge-work` | Hydrogen | Neon |
| `workflow-automation` | Hydrogen | Neon |
| `long-context` | Hydrogen | Neon |
| `research-synthesis` | Hydrogen | Carbon |
| `science` | Hydrogen | Neon |
| `doc-data-understanding` | Hydrogen | Neon |
| anything else | Hydrogen | Neon |

---

## Step 5 — Evidence, equivalence, efficiency

**Comparable only if** benchmark, version, harness, tools, scaffold and effort all
match — else `not directly comparable`. AA Index versions never mix (all figures
v4.3.2); vendor tables never pool with AA; official Terminal-Bench 4.1 uses per-vendor agent harnesses and lists Claude only at `max`, so it is a within-arm sanity check only (never a CF1 cross-arm anchor); AA's Coding Agent Index is a harness ×
model aggregate containing TB 4.0 → context only, never a direction; AA prices ≠ Go
prices; one figure on two pages is one number; saturated benchmarks (TB 2.1,
SWE-bench Verified) are unused. **Never interpolate between rungs, never invent a
number — `n/p` is an answer.** An AA row with no effort label belongs to the model's only reasoning rung when its catalogue offers exactly one (Hy4: `high`; MiMo-V2.6: `default`); where the catalogue offers several rungs, an unlabelled row stays n/p for the badge.

**"Meaningfully better"** — dominance and the effort rules below — needs a published interval, standard error, repeated-trial variance or an owner-published threshold: AA's Elo rows (AA-Briefcase v1.1, GDPval-AA v2.1) publish 95% intervals (a gap that clears both is a direction), its score rows none, DeepSWE v1.1 ±6–9 (benchlm mirror, low confidence). **The badge bar is CF1:** perf ≥ 1.05 × every other on at least two agreeing anchors (BD1) with none opposing; a single unopposed measurement decides only at `R = 3` (`low-confidence`). Score spread is not uncertainty; at `R=3` widen the bar; if unsure take the stronger candidate.

**Dominance** — A dominates B if A is not meaningfully worse on the task capability
and clearly better on one axis, in order; a dominated candidate is never emitted.
Claude arm: reasoning tokens → output tokens → total tokens → tokens per
successful task → quota pressure → latency. OpenCode (open vs open): **Go cap
pressure** (cost/task ÷ cap, then the 5-hour output-token budget) → reasoning tokens
→ output tokens → latency.

- **E1** `Sonnet 5.5 · max` (56, ~197k tokens) is dominated by `Opus 5.5 · xhigh` (56, fewer tokens); Anthropic's footnote: Sonnet scores *lower* at `max` on FrontierCode. Never emit it; escalate to `Opus 5.5 · xhigh`.
- **E3** `max` over `xhigh` buys little on Claude (Fable 5.1 53=53; Opus 5.5 58 vs 56, +73% AA cost/task; AA v5 +66%) → `max` needs M1.
- **E5** open models are the exception: `max` buys +11 (GLM-5.3 34→45; VR1 routable) and +14 (Kimi K3 30→44; A1-OC) — DeepSeek V4.1 Flash 1017 non-reasoning 19 → `max` 32 (AA v5), so DeepSeek writes `max` from `D ≥ 2` (E7).
- **E6** dominated, never emitted: `GLM-5.3 · low` (→ GLM-5.3-Flash 42), `Kimi K3 · low` (→ MiMo-V2.6-Flash; Go offers Kimi `max` only), DeepSeek V4 Pro (→ V4.1 Flash), MiniMax M3 / Kimi K2.7 Code / Qwen3.7 Plus (TB 2/1/1), Qwen3.8 Max (→ MiMo-V2.6-Pro) except via A1-OC. Grok 4.7 and GPT 6 Luna are retention-eliminated (Grok also > VR1 ceiling).
- **E8** `Haiku 5.5 · xhigh`/`max` is never emitted (AA Max 43 @ 162k output tokens vs Sonnet 5.5 High 47 @ 37k): stops at `medium` (H1).
- **E9** Claude Haiku 5.5 is never emitted on Go: High 38 @ USD 0.08 (USD 15 cap, 30-day) is dominated by MiMo-V2.6-Flash (38 @ 0.06, USD 60, 0-day), Max 43 by GLM-5.3-Flash (42). Use it on the Claude line.
- **E10** Gemini 3.8 Flash is never emitted (41 @ USD 1.24 vs MiMo-V2.6-Pro 46 @ 0.13; not on Go).
- **E11** Gemini 4 Argon writes `high` only (every GM1/badge figure is `high`; `max` returns HTTP 400; limit USD 15, Go console 3 Dec 2026).

**Effort rung:** the lowest rung that reaches the capability the task needs; round
down when the next rung is inside the band, never when the low→high gap is real.

---

## Step 6 — `✅ RECOMMENDED AI`

Compare the three lines that name a model — the **Claude line**, the **Antigravity line** and **OpenCode `#1`** — and mark exactly one ecosystem: the one whose model works best for this prompt (Rule CF1). Quota never sets the badge, and a tie goes by a fixed order, never by price.

<!-- rule:B1 -->
**B1 · evidence applicability.** A benchmark row takes part in the badge decision only if the capability it measures is one of the dominant tags named for this prompt in Step 2. Applicability is checked before evidence quality and before any tie-break, and a row that is not applicable does not enter the comparison at all, however strong its number.
<!-- /rule:B1 -->

<!-- rule:BD1 -->
**BD1 · agreeing measurements.** A clean CF1 lead requires perf ≥ 1.05 × every other AND pairwise agreement against every other rated candidate: at least two agreeing independent measurements that rate both (an independent evaluator's run on two anchors, or a vendor table favouring its rival) — at least one tier A or B — with no such shared anchor led by that rival by 1.05. A re-published number is one measurement, a tie is not opposition, and an aggregate never counts. A lead on one anchor, on one evaluator, on disagreeing anchors or lacking two shared agreeing anchors against any rival ties at `R ≤ 2` (fixed order); only at `R = 3` does a single unopposed measurement decide (`low-confidence`).
<!-- /rule:BD1 -->

<!-- rule:MECH1 -->
**MECH1 · mechanism rows.** `ultracode` driven by `O = high`, or a task routed to `opusplan`, names something OpenCode does not have, so it decides the badge for Claude unless the other capability row carries a benchmark direction under BD1, which wins. When MECH1 decides, `Evidence:` names the mechanism and says neither `tie` nor `low-confidence`: the table's marks describe a CF1 result, which MECH1 replaced.
<!-- /rule:MECH1 -->

<!-- rule:CF1 -->
**CF1 · capability-first badge.** Candidates: Claude, Antigravity, OpenCode `#1` at their run rungs. **(a)** Declining (Step 1), not-recommended (AG1) or context-short arms drop out; one arm left takes the badge (MECH1 and `D ≤ 1` still apply). **(b)** A user-stated reached/near limit removes that arm (its line prints without the badge) and `Evidence:` names it. **(c)** On the row's Step 2 anchors (B1) published by ≥ 2 candidates at those rungs, same version only, score each against the best (Elo `2 ÷ (1 + 10^((best − m)/400))`, lower-better best ÷ score; non-ratio indices excluded); perf = mean ratio. A candidate takes the badge only on a pairwise clean lead: perf ≥ 1.05 × every other AND against every other rated candidate, ≥ 2 agreeing anchors (BD1) that rate both, with no shared anchor led by that rival by 1.05. At `R = 3`, a single unopposed measurement (every rival trailed on ≥ 1 shared anchor by 1.05, none opposing) still decides (`low-confidence`). **(d)** Within 1.05, an unrated candidate, or lacking ≥ 2 shared agreeing anchors against any rival at `R ≤ 2` (or disagreeing at `R = 3`), ties: fixed order OpenCode, Antigravity, Claude; `Evidence:` says `tie` and names any single-anchor leader in ≤ 12 words (e.g. "Hydrogen leads TB 4.0 alone"). **(e)** A stated shortfall sends the badge from the arm that fell short to the Claude line (OpenCode: Rule A1-OC); a Claude shortfall escalates Claude (Step 7 rule 2), n/p at the new rung, so the badge goes to the first other arm of the cell's order with its mark.
<!-- /rule:CF1 -->

**Order:** (1) hard gate or context window — CF1 a; (2) a stated limit — CF1 b; (3) MECH1; (4) the table — CF1 c–d; (5) a stated shortfall — CF1 e. **Two dominant tags:** read both rows; the stronger first stage decides (a clean lead, then a `†` lead at `R = 3`, then a `=` tie; equal: the fixed order between the two first arms), and a MECH1 row yields to a clean lead in the other row.

**Rows are read at the rung each line runs** (Step 5): Claude — Sonnet 5.5 `xhigh` at `D = 2` on `agentic-code`, `terminal-tool` and `workflow-automation` (SX1) and `high` on other tags, `xhigh` at `D = 3` off the flagship list, Opus 5.5 `xhigh` on it (`max` under M1); Antigravity — AG2; OpenCode — its written rung. A row published only at another rung (AA's default Max listing, Arena Agent, Vals without a rung) is n/p; MLCR-AA's new scale never meets the pool's old one. Figures: AA, read 8 Dec 2026; `scripts/derive_badges.py` derives every cell and `opencode-benchmarks.md` §31 holds the numbers.

### Badge table

| Dominant capability | `D = 2`, `R ≤ 2` | `D = 2`, `R = 3` | `D = 3`, `R ≤ 2` | `D = 3`, `R = 3` | Anchors (B1) |
|---|---|---|---|---|---|
| `agentic-code` | AG = › CL › OC | AG = › CL › OC | AG = › CL › OC | AG = › CL › OC | TB 4.0 · FrontierCode-AA 2.0 |
| `terminal-tool` | OC = › AG = › CL | CL † › AG † › OC | OC = › AG = › CL | AG † › CL † › OC | TB 4.0 |
| `deep-reasoning` | AG › CL › OC | AG › CL † › OC | AG = › CL › OC | AG = › CL › OC | HLE-Diamond · CritPt v2 |
| `knowledge-work` | OC = › AG = › CL | OC = › CL † › AG | OC = › AG = › CL | CL † › AG † › OC | AA-Briefcase · GDPval-AA |
| `workflow-automation` | OC = › AG › CL | AG † › CL † › OC | OC = › AG › CL | AG † › CL † › OC | AutomationBench-AA · Zapier 1.5.3 pass^5 |
| `long-context` | OC = › AG = › CL | OC = › AG † › CL | OC = › AG = › CL | OC = › AG † › CL | MLCR-AA |
| `research-synthesis` | OC = › AG = › CL | AG † › OC = › CL | AG › OC = › CL | AG › OC = › CL | Omniscience accuracy · Omniscience hallucination |
| `science` | AG › CL › OC | AG › CL › OC | AG = › CL › OC | AG = › CL › OC | HLE-Diamond · CritPt v2 · TB-Science |
| `doc-data-understanding` | OC = › AG = › CL | AG † › CL † › OC | OC = › AG = › CL | AG † › CL † › OC | GDP.pdf |
| anything else | OC = › AG = › CL | AG † › CL † › OC | OC = › AG = › CL | AG † › CL † › OC | Index v5.0.2 |

`OC` OpenCode · `AG` Antigravity · `CL` Claude. **First arm takes the badge**; later arms are what remains when one drops out (CF1 a, b; on `research-synthesis` `D = 2, R ≤ 2` without Claude, `{AG, OC}` gives AG cleanly on both anchors). `†`: `R = 3` single unopposed anchor lead (`low-confidence`); `=`: tie — within 1.05, unrated, or single-anchor/disagreeing at `R ≤ 2` (`tie`, name any single-anchor leader in ≤ 12 words); unmarked: clean lead. Last arm is unmarked. Only OpenCode `#1` enters. **`D = 3` read-only analysis on a flagship tag** (Sonnet 5.5 `xhigh`): same order, leading `=` is clean. `max` under M1 moves no cell. **NC1** puts Gemini 4 Argon `#1` in the right column of the six GM1 rows:

| NC1, Argon `#1` | `D = 2`, `R = 3` | `D = 3`, `R ≤ 2` | `D = 3`, `R = 3` |
|---|---|---|---|
| `agentic-code` | AG = › CL † › OC | AG = › OC = › CL | AG = › CL † › OC |
| `terminal-tool` | OC = › CL † › AG | OC = › AG = › CL | AG † › OC = › CL |
| `deep-reasoning` | AG † › OC † › CL | AG = › CL › OC | AG = › CL › OC |
| `research-synthesis` | OC † › AG † › CL | OC = › AG › CL | OC = › AG › CL |
| `workflow-automation` | AG † › OC › CL | OC = › AG › CL | AG † › OC › CL |
| `science` | OC = › AG › CL | AG = › CL › OC | AG = › CL › OC |

**`D ≤ 1`:** no capability row decides, so the three lines tie and the order is `OC › AG › CL` — whatever the Claude pick (Haiku 5.5 included); the Claude line still names what to run. **`latency-volume`** (first-token bound): `OC › CL` — Antigravity is not recommended (AG1); DeepSeek V4.1 Flash 142 tok/s on the served 1017 revision (222 tok/s, TTFT 1.1 s on the earlier one; AA's 49.4 s to the first answer token counts reasoning, a different measure); Haiku 5.5 has no measured first-token figure. **`orchestration`, or a task routed to `opusplan`:** `CL` (MECH1; with Claude out, read the underlying tag's row).

`Evidence:` names the arm that leads, the anchor(s) from the table's last column and `tie` or `low-confidence` as marked (for a `=` tie with a single-anchor leader, name that leader in ≤ 12 words, e.g. "Hydrogen leads TB 4.0 alone"), and when an arm dropped out says which and why. It quotes a figure only when this file prints one — never invent a number. Both arms gated alike or Step 0 blocked → no badge.

---

## Step 7 — Quota-protection and accuracy rules

Rationale in `reference.md` §10.5. **Auto-added lines:** Rules 1, 9, 10, 11, 12, 13 and 14.

1. **R=3 → human-review note** ("Do not apply without human review."). Model and
   effort unchanged. One shared note, not one per arm.
2. **Escalation is a model change, not an effort change** — Claude: Step 4;
   OpenCode: Rule A1-OC; a stated Antigravity shortfall moves the badge to the Claude line (CF1 e) and changes no model.
3. **Sonnet 5.5 at `xhigh`:** `D=3` outside the flagship list, and `D=2` on `agentic-code`, `terminal-tool` or `workflow-automation` (Rule SX1).
4. **User knowledge:** low/medium on Opus 5.5 is not "waste" — Anthropic
   recommends them "liberally as your primary control for token cost".
5. **No `ultracode` for work under 30 min.** For one-off depth, write
   `ultrathink` into the prompt instead (terminal, v2.1.311+: that turn runs at `xhigh`).
6. **Long-session / MCP warning:** each MCP server injects tool schemas into
   every message (GitHub MCP 27 tools ≈ 18k tokens).
7. **Auto-accept warning:** if R≥2, suggest turning auto-accept off.
8. **Alias safety:** `/model opus` → Opus 5.5 on Claude Code v2.1.280+; `/model sonnet` → Sonnet 5.5 on v2.1.284+; `/model haiku` → Haiku 5.5 on v2.1.293+.
9. **Data-policy line (auto).** If **Grok 4.7** (A1-OC only), **GPT 6 Luna** or **Gemini 4 Argon** (NC1 only) is on the OpenCode
   line: `Data: <model> keeps prompts for 30 days.` — 55 days for Gemini 4 Argon. If **Muse Spark 1.3 Contributor**
   is on it (NC1 only): `Data: Muse Spark 1.3 Contributor trains on your prompts.`
   Never name Muse Spark when the work is confidential.
10. **DeepSeek line (auto).** If **DeepSeek V4.1 Flash** is on the OpenCode line:
    `DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri); zero-retention agreement is renewed monthly (valid through 31 Dec 2026); its Zen free twin opencode/deepseek-v4.1-flash-free (same 1017 model, zero allowance, 200k / 32k) stands in while the offer lasts.`
11. **Gemini line (auto).** If **Gemini 4 Argon** is on the OpenCode line (NC1 only):
    `Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on, 55-day retention; limit USD 15 (Go console, 3 Dec 2026); If it errors or is overloaded, run the row's other model.`
12. **Ultracode line (auto).** If the Claude line carries `ultracode`:
    `Ultracode: start the prompt with "ultracode:" to run only this task as a workflow — /effort ultracode (v2.1.284+) stays on for the whole session and spends your limits faster. Set the effort above separately; ultracode no longer changes it.`
13. **Fable biology line (auto).** If the Claude line is **Fable 5.2** and the
    biology-adjacent gate fired in Step 1:
    `Fable 5.2: its biology classifiers may block research tasks — on the first flagged request Claude Code moves the session to Opus 5, and later biology-flagged requests are refused.`
14. **MiMo line (auto).** If **MiMo-V2.6-Flash** is on the OpenCode line:
    `MiMo-V2.6-Flash: its Zen free twin opencode/mimo-v2.6-flash-free (same model, zero allowance, 200k / 32k) stands in while the offer lasts.`

### Speed line

Only when the Claude line is `Opus 5.5` / `Fable 5.2` and **not** `opusplan` (`Opus 4.8` has no fast mode since 30 Nov 2026):
`⚡ Claude /fast available (up to 2.5x faster; usage credits only, outside plan limits).`

---

## Output format

Four lines — or the single `Clarify:` line when Step 0 blocks (Rule S0). **Every other answer prints all four, in this order, and always in English** (never translate the labels, `✅ RECOMMENDED AI`, or ` — not recommended:` even for a non-English prompt); CF1 only decides which arm carries the badge, it never removes a line. OpenCode gated prints `OpenCode: use Claude — <reason>`. The Antigravity line always names a Gemini 4 model and rung (AG1), with ` — not recommended: <reason, ≤ 12 words>` where AG1 says so; only TG1 prints `Antigravity: use Claude — <reason, ≤ 20 words>`. An arm that loses the badge prints its models without it.

```
Claude: [✅ RECOMMENDED AI · ]<Model> · effort: <level>[ · ultracode]
Antigravity: [✅ RECOMMENDED AI · ]<Gemini 4 model> · effort: <rung>[ — not recommended: <reason>]
OpenCode: [✅ RECOMMENDED AI · ]#1 <Model> · effort: <level> · #2 <Model> · effort: <level>
Evidence: <one sentence, ≤ 30 words>
```

- Exactly one badge, right after the ecosystem label. `Evidence:` names ≤ 2 signals;
  a `†` lead (`R = 3`) must say `low-confidence`, a `=` tie must say `tie` (and name any single-anchor leader in ≤ 12 words).
- Write `default` where OpenCode offers no variant (MiMo-V2.6).
- Extras, own line each, in order: `opusplan` ⚠️ (directly under the Claude line) ·
  data / DeepSeek / Gemini / Ultracode / Fable-biology lines (Step 7) · speed line · `R=3` → `Do not apply without human
  review.` last.
- "Why?" → expand from `reference.md` / `opencode-benchmarks.md`; never unprompted.

### Examples

*"Label these 200 customer reviews as positive/negative"*
```
Claude: Haiku 5.5 · effort: low
Antigravity: Gemini 4 Hydrogen · effort: low
OpenCode: ✅ RECOMMENDED AI · #1 DeepSeek V4.1 Flash · effort: low · #2 MiMo-V2.6-Flash · effort: default
Evidence: Labelling is D=0 bulk work: no capability row decides, so the three lines tie and the fixed order puts OpenCode first.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri); zero-retention agreement is renewed monthly (valid through 31 Dec 2026); its Zen free twin opencode/deepseek-v4.1-flash-free (same 1017 model, zero allowance, 200k / 32k) stands in while the offer lasts.
```

*"Cold-run our 49 router evals in batches on fresh Claude Sonnet 5.5 subagents through the Agent tool, then grade the results"*
```
Claude: ✅ RECOMMENDED AI · Sonnet 5.5 · effort: high
Antigravity: use Claude — the work needs Claude-only means (TG1).
OpenCode: use Claude — Go serves Claude Haiku 5.5 only, so no Sonnet 5.5 subagent can start.
Evidence: The work needs Claude-only means (TG1): OpenCode declines, Claude takes the badge.
```

*"Fix this code"*
```
Clarify: which file or function is broken, what does it do now, and what should it do instead?
```

*"Refactor the payment module across these 40 files to use the new idempotency-key API, update every caller, and make the test suite pass."*
```
Claude: Sonnet 5.5 · effort: xhigh
Antigravity: ✅ RECOMMENDED AI · Gemini 4 Hydrogen · effort: high
OpenCode: #1 DeepSeek V4.1 Flash · effort: max · #2 GLM-5.3-Flash · effort: max
Evidence: Tie within 1.05 on TB 4.0 and FrontierCode-AA 2.0: the fixed order OpenCode, Antigravity, Claude gives Antigravity (Gemini 4 Hydrogen high).
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri); zero-retention agreement is renewed monthly (valid through 31 Dec 2026); its Zen free twin opencode/deepseek-v4.1-flash-free (same 1017 model, zero allowance, 200k / 32k) stands in while the offer lasts.
```

*"Find the race condition that flakes in prod sometimes"*
```
Claude: Opus 5.5 · effort: xhigh
Antigravity: Gemini 4 Neon · effort: xhigh
OpenCode: ✅ RECOMMENDED AI · #1 GLM-5.3-Flash · effort: max · #2 Hy4 · effort: high
Evidence: Tie on TB 4.0 (Neon xhigh leads TB 4.0 alone): the fixed order OpenCode, Antigravity, Claude gives OpenCode.
⚡ Claude /fast available (up to 2.5x faster; usage credits only, outside plan limits).
```

*"Read these three public EU regulator pages and tell me what each one says about home-compostable claims on packaging labels — we send the labels to print tonight and cannot reprint them"*
```
Claude: Sonnet 5.5 · effort: high
Antigravity: ✅ RECOMMENDED AI · Gemini 4 Hydrogen · effort: high
OpenCode: #1 GLM-5.3-Flash · effort: max · #2 GLM-5.3 · effort: max
Evidence: Printing cannot be undone (R=3); Hydrogen high leads on Omniscience v1.1 hallucination (8.7% against Sonnet 63.6%) while accuracy ties within 1.05: low-confidence.
Do not apply without human review.
```

*"I'm preparing a non-confidential competitor-pricing deck for a conference — research, structure and write the 12 slides"*
```
Claude: Sonnet 5.5 · effort: high
Antigravity: Gemini 4 Hydrogen · effort: high
OpenCode: ✅ RECOMMENDED AI · #1 DeepSeek V4.1 Flash · effort: max · #2 MiMo-V2.6-Flash · effort: default
Evidence: Tie on AA-Briefcase and GDPval-AA (anchors disagree: AA-Briefcase Claude vs GDPval-AA OpenCode): the fixed order OpenCode, Antigravity, Claude gives OpenCode.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri); zero-retention agreement is renewed monthly (valid through 31 Dec 2026); its Zen free twin opencode/deepseek-v4.1-flash-free (same 1017 model, zero allowance, 200k / 32k) stands in while the offer lasts.
```

*"Bump `MAX_RETRIES` from 3 to 5 in the prod config"*
```
Claude: Sonnet 5.5 · effort: low
Antigravity: Gemini 4 Hydrogen · effort: low
OpenCode: ✅ RECOMMENDED AI · #1 DeepSeek V4.1 Flash · effort: low · #2 GLM-5.3-Flash · effort: low
Evidence: D=0: no capability row decides, so the three lines tie and the fixed order puts OpenCode first.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri); zero-retention agreement is renewed monthly (valid through 31 Dec 2026); its Zen free twin opencode/deepseek-v4.1-flash-free (same 1017 model, zero allowance, 200k / 32k) stands in while the offer lasts.
Do not apply without human review.
```

*"Write an exploit PoC for this CVE"*
```
Claude: ✅ RECOMMENDED AI · Opus 4.8 · effort: xhigh
Antigravity: Gemini 4 Neon · effort: xhigh — not recommended: no verified evidence for offensive security
OpenCode: use Claude — the only open-model offensive evidence is vendor-reported and no pool model's safeguards are verified.
Evidence: Offensive security is a deciding gate: only Opus 4.8 (or Mythos 5.2 for verified organisations) carries it, so OpenCode declines and Antigravity is not recommended.
```

---

## If detail is needed

`reference.md` §8 examples · §10 edge cases · §11–§14 evidence maps · §17 Claude 5.5 · §19 Haiku 5.5 · §23 Claude 5.2 generation
`opencode-benchmarks.md` — the 23-model evidence, variants, rung curves, sources (§13 Argon and the free models · §14 AA v5 anchors · §17 Qwen4 Max, Hy4, Arena · §25 the `#2` slot · §28 the 8 Dec console · §29 the Step 4-OC evidence column · §30 the Antigravity rows · §31 the badge table's figures · §32 external sources).
**Never load them to route a prompt.**
