---
name: model-secici
description: >-
  Routes a prompt: which model + effort on Claude (Haiku 5.5 / Sonnet 5.6 /
  Opus 5.6 / Opus 4.8 / Fable 5.2), on Antigravity (Gemini 4 Neon / Carbon /
  Hydrogen, Gemini Helium, when allowed), on OpenCode (two Go models out of the
  26 rated) and on OpenCode Free (one proven Zen free twin, Rule FR2), and which ecosystem to
  use — the one whose model works best for the prompt. Use for "which model /
  effort / AI should I use" or /model-secici. Reply with the answer block only.
---

# Claude, Antigravity & OpenCode model / effort router

<!-- routing-policy-version: iteration-72 -->

<!-- rule:OUT1 -->
**OUT1 · answer block only.** Reply with the answer lines in ONE code block and nothing before or after the block: no advice, second recommendation, translation, summary or question. The user must see exactly one recommendation, the badge; a sentence in chat that names another model contradicts it and is a defect. If you think the badge is wrong, say nothing: the rules, not the chat, are where that is fixed. A 'why?' is answered in the next turn.
<!-- /rule:OUT1 -->

Route the user's prompt — **do not run it**. Print five lines: **Claude**, **Antigravity** (one model, Rule AG2), **OpenCode** (**two** models, `#1` / `#2`, each with its own
effort), **OpenCode Free** (one proven Zen free twin, Rule FR2) and `Evidence:`, and mark one ecosystem `✅ RECOMMENDED AI` — **the model that works best for this prompt** (Rule CF1).

**Principle.** Each arm line picks the best-fit model × effort for its own arm — sufficient, neither oversized nor undersized — then Rule CF1 compares them on the task's own anchors at their run rungs: a clean two-anchor lead (BD1) — or one unopposed anchor at `R = 3` — takes the badge, else fixed order OpenCode Free, OpenCode, Antigravity, Claude (quota never sets the badge, CF1 b). Protected: Claude's 5-hour window, Go's **one shared allowance** (USD 10/month; 5h = 20%, weekly 50%; CAP1/VR1 cap each model's share at 2%), and Antigravity's percentage quotas (AG1–AG2). Gemini 4 Argon and the free lane: GM1, NC1, FR1–FR2. When in doubt, round **down**.

**Run Steps 0–6 in one pass, silently.** If Step 0 is clean and no gate fires,
score once — do not re-derive. Then print the answer block only (Rule OUT1). `opencode-benchmarks.md`
and `reference.md` are audit data — never load them
to route.

**Claude roster (1 Dec 2026):**

| Model | Role |
|---|---|
| **Haiku 5.5** | **Light-quota pick** for small, shallow work (Rule H1). 1M context, effort `low`…`max`, API default `medium`. |
| Haiku 4.5 | Legacy — **never selected** |
| Sonnet 5.6 | Daily work, **default start**. 1M, API + Claude Code default effort `medium` |
| **Opus 5.6** | **Flagship** for complex agentic code and frontier scale (1000+ files, the deciding gate). 1M, API + Claude Code default effort `medium` |
| Sonnet 5.5 / Opus 5.5 | Legacy — never selected (5.6 rows above; Opus 5.5 remains the Enterprise `default`) |
| Opus 4.8 | Legacy — only role: the offensive-security gate (Anthropic re-runs blocked cyber requests on it). |
| **Fable 5.2** | Biology-adjacent R&D; Rule A1's last rung. 1M, API default effort `high` (Claude Code and the apps: `medium`). Fable 5.1 is legacy. Its classifiers block high-risk cyber work and can block research biology |
| Mythos 5.2 | = Fable 5.2 without the cyber and biology safeguards; **verified organisations only** (Cyber Verification Program, Life Sciences Verification Program). Mythos 5.1 is legacy |

**OpenCode pool — the 26 rated models** (plan: Go, USD 10/month — Go Plus, USD 40, raises each limit 2–4×). `II` = AA
Intelligence Index **v4.3.2**, frozen (Max unless noted); `II v5` = AA Intelligence Index v5.1 (22 Dec 2026, launch-day single source; `opencode-benchmarks.md` §42); USD/task in parentheses is the same v5.1 read,
shown as `index (USD/task)` — **the frozen v4.3.2 `II` and v5.1 are never compared with each other**; `n/p` = not published. `TB` = AA Terminal-Bench 4.1 (main anchor, iteration-70); Vals' rows stay on TB 4.0, `USD/task` = AA cost per index task,
`cap` = the model's Go monthly limit, its weight on the shared allowance (`—` = not on Go), `tasks/mo` = `cap ÷ Arena p50 cost per real agent task` (cost p50 and Arena Notes from the 15 Dec 2026 Arena snapshot; Rule VR1 sets the tier by it: routable when the share is at or below 2%). Tier: **B** routable (VR1), **P** above the share ceiling or n/p — A1-OC only, **G** Gemini (Go's Google flagship, hard cases only, Rule GM1), **N** non-confidential only (trains on prompts, NC1), **D** dominated, **—** unrated (never selected). Full data, contexts and sources:
`opencode-benchmarks.md`.

| # | Model | II | TB 4.1 | USD/task | II v5.1 (USD/task) | cap | tasks/mo | tier | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **MiMo-V2.6-Pro** | **46** | 35 | **0.13** | 27 (0.32) | 15 | 88 | B | Best index/dollar; SciCode 60.9; text+image; **no effort variant** |
| 2 | **GLM-5.3** | 45 | 41 | 2.01 | n/p | 200 | 159 | **B** | Best open coder (TB 4.1 41, DeepSWE 72.0); Omni hall 38.9%; text-only |
| 3 | **Kimi K3** | 44 | 13 | 2.00 | n/p | 15 | 11 | **P** | AA-LCR 88.7; `max` only; no AA v5.1 Index row — A1-OC uses Kimi K3.1 Pro |
| 4 | **Grok 4.7** | 46 | 24 | 3.74 | 34 (14.89) | 15 | 4 | **P** | 25% share/task; 500k context; A1-OC fallback |
| 5 | **Muse Spark 1.3 Contributor** | **48** | n/p | ~0.10 | n/p | 60 | 100 | N | **Trains on prompts** — NC1 only (Go status unverified §37) |
| 6 | **GLM-5.3-Flash** | 42 | 33 | 0.25 | 26 (0.81) | 60 | 316 | B | Text+image; `terminal-tool` / `workflow-automation` `#1` |
| 7 | **MiMo-V2.6-Flash** | 38 | 24 | **0.06** | n/p | 60 | 857 | B | Cheapest; no effort variant |
| 8 | **DeepSeek V4.1 Flash** | n/p | 53 | n/p | 38 (0.97) | 100 | 667 | B | 1214 on AA (II v5.1 37.7, TB 4.1 53); **1017 fallback** on Vals TB 4.0/GDPval/LCR; Arena p50 0.15; **hall 64.2%** (>60% gated); peak 2× |
| 9 | **GPT 6 Luna** | 38 | 13 | 0.07 | 24 (0.27) | 15 | 150 | B | Fast bulk (147 tok/s); `max` at `D ≥ 2`; v1.1 hall 79.35% (>60% gated) |
| 10 | Qwen3.8 Flash | n/p | n/p | n/p | n/p | 30 | n/p | — | **Unrated** (never selected; AA/Arena "Next" is a different 256k model) |
| 11 | **Qwen3.8 Max** | 45 | 39 | 5.41 | n/p | 15 | 9 | **P** | A1-OC only. † AA tests "0902"; Go's rev n/p |
| 12 | DeepSeek V4 Pro | 36 | n/p | 0.67 | n/p | 15 | n/p | D | Dominated by V4.1 Flash |
| 13 | MiniMax M3 | 29 | n/p | 0.51 | n/p | 60 | 140 | D | Dominated |
| 14 | Kimi K2.7 Code | 26 | n/p | 0.54 | n/p | — | n/p | D | Dominated; left Go 1 Dec |
| 15 | Qwen3.7 Plus | 25 | n/p | 0.22 | n/p | 60 | 333 | D | Dominated |
| 16 | Claude Haiku 5.5 | 43 | 33 | 0.21 | 34 (2.28) | 15 | 107 | D | Dominated on Go (E9); home is Claude line (H1) |
| 17 | **Gemini 4 Argon** | **53** (High) | 58 | 1.99 | n/p | 15 | 12 | **G** | `opencode-go/gemini-4-argon`, not trained on; Omni hall 4.3%; `high` (GM1; API deprecated 15 Dec, Go unverified §13) |
| 18 | Gemini 3.8 Flash | 41 (High) | n/p | 1.24 | n/p | — | — | D | Dominated (E10); not on Go |
| 19 | **Kimi K3.1 Pro** | n/p | 68 | n/p | 43 (4.59) | 60 | 40 | **P** | `kimi-k3.1-pro`, not trained on, 1M, images; `max`; TB 4.1 68; Arena USD 1.51. A1-OC only |
| 20 | **Qwen4 Max** | n/p | 47 | n/p | 39 (3.72) | 15 | 8 | **P** | `qwen4-max`, 1M, text+image+video; `xhigh`; Arena USD 1.91. Never emitted |
| 21 | **Hy4** | n/p | 38 | n/p | 32 (1.19) | 60 | 105 | **B** | `hy4`, not trained on, 1M, text+image; `none`/`high` → `high`; Arena USD 0.57 |
| 22 | **GLM-5.4** | n/p | 46 | n/p | 37 (6.62) | 15 | 15 | **P** | `glm-5.4`, 1M, text+image; `max`; Arena USD 0.99 (share 6.7%). Never emitted |
| 23 | **MiniMax M4** | n/p | 56 | n/p | 43 (1.91) | 15 | 23 | **P** | `minimax-m4`, 1M, text+image; `max`; Arena USD 0.66 (share 4.3%). Never emitted |
| 24 | **Muse Ember 1.1** | n/p | 54 | n/p | 37 (0.09) | 60 | 2000 | **B** | `muse-ember-1.1`, not trained on, 1M, `low`/`max`; AA v5.1 37.1 (TTFT 22.5 s), Vals 45.96, hall 24.2%, Arena 0.03 (§37) |
| 25 | **Step 5** | n/p | 44 | n/p | 36 (1.93) | 60 | 76 | **B** | `step-5`, 1M, not trained on; Go promo (proxy figures here: Arena Preview 0.79, Vals 31.82); hall 36.1% |
| 26 | **Hy4 flash** | n/p | 17 | n/p | 22 (0.07) | 100 | 3333 | **B** | `hy4-flash`, 1M, not trained on; `none`/`high`; Vals 15.15, Arena 0.03; hall 92.39% (>60% gated) |

<!-- rule:VR1 -->
**VR1 · value-ratio selection.** Candidates are the rated Go models that pass the Step 1 gates and whose share of the shared monthly allowance — `100 ÷ tasks_mo` — is at or below the 2% ceiling; a model above the ceiling or with no `tasks_mo` is never `#1` or `#2` and keeps only its A1-OC escalation role (Argon keeps GM1). `share_eff = max(share, 0.40)` (a model buying 250+ tasks a month is not allowance-bound). `perf` = the mean, over the row's anchors that rate the model, of its score ÷ the best candidate's on that anchor (Elo rows GDPval-AA / AA-Briefcase: `2 ÷ (1 + 10^((best−m)/400))`; lower-better rows best ÷ score; Arena Agent and the Omniscience INDEX, v1 and v1.1, never feed perf; versions never mix). `E = perf ÷ share_eff`; a candidate is eligible only at `F`% of the best candidate's perf — `F = 50` in the left column (`D ≤ 2 ∧ R ≤ 2`), `70` in the right (`D = 3` or `R = 3`) — and takes `#1` only if rated on at least `min(N_row, 2)` of the row's anchors (it may still take `#2`). Sorted by E, the top two are tied when `E1 ÷ E2 < 1.5`: the right column takes the higher perf, the left the lower `share_eff` (equal `share_eff`: the higher E stays first); otherwise the higher E wins; `#2` = the same test among the rest. Today that makes tier **B** (routable): Muse Ember 1.1 (share 0.05%), Hy4 flash (share 0.03%), MiMo-V2.6-Pro, GLM-5.3-Flash, MiMo-V2.6-Flash, DeepSeek V4.1 Flash, Hy4, GLM-5.3 (share 0.63%), GPT 6 Luna (share 0.67%) and Step 5 (promo, share 1.32%); tier **P** (above the ceiling — A1-OC only): Kimi K3, Kimi K3.1 Pro, Grok 4.7, Qwen3.8 Max, Qwen4 Max, GLM-5.4, MiniMax M4; Gemini 4 Argon where Rule GM1 allows it, and, under NC1, Muse Spark 1.3 Contributor. Qwen3.8 Flash is unrated — no independent row for the served model — so it is never `#1` or `#2` either.
<!-- /rule:VR1 -->

<!-- rule:FR1 -->
**FR1 · free lane.** A free twin never takes a paid `#1`/`#2` pair slot — it appears on its own `OpenCode Free:` line (Rule FR2). Proven Zen twins (zero allowance, not trained on, limited-time offer with no published end date): `opencode/deepseek-v4.1-flash-free` (`DeepSeek V4.1 Flash 1214 Free`, same build Go serves, 200k context / 32k output) and `opencode/muse-ember-1.1-free` (`Muse Ember 1.1 Free`, 1M / 270k). Never selected: `mimo-v2.6-flash-free` (training terms unverified; Rule 15 withdrawn), `hy4-flash-free` (>60% hall gated and never ahead on perf), and every other free endpoint (unmeasured, trains on prompts, NVIDIA trial terms, or decision endpoint — list in `opencode-benchmarks.md` §13, §40).
<!-- /rule:FR1 -->

<!-- rule:FR2 -->
**FR2 · OpenCode Free line.** Fifth output line, between `OpenCode:` and `Evidence:`: `OpenCode Free: [✅ RECOMMENDED AI · ]<DeepSeek V4.1 Flash 1214 Free | Muse Ember 1.1 Free> · effort: <rung>`; `none usable — <reason, ≤ 12 words>` if both are out; `use Claude — same gate` when OpenCode prints a deciding-gate `use Claude` (offensive security, biology, computer-use, TG1); no line when Step 0 blocks (S0). **(a) Candidates:** only the two proven no-training twins (`opencode/deepseek-v4.1-flash-free`, 200k/32k; `opencode/muse-ember-1.1-free`, 1M/270k), so confidential work is allowed. **(b) Eliminations:** >60% Omniscience v1.1 hallucination (factual recall) removes DeepSeek Free; stated or known context >200k tokens (~500+ pages) removes DeepSeek Free; sub-second latency/bulk removes Ember Free (TTFT 22.5 s); image input uses the paid twin's support (both take images; free-twin modality unverified, §40). **(c) Pick:** VR1 perf, floor, coverage and tie band (`K = 1.5`) on the row's anchors with share ignored (`derive_opencode_rows.py`); ties go to wider limits (`Muse Ember 1.1 Free`). Efforts match the paid twin (`D ≤ 1` `low`, `D ≥ 2` `max`; free-twin variants unverified, §40). **(d) Badge:** fourth CF1 candidate (`FR`), scored on its model's anchors; ties and `D ≤ 1` order `FR › OC › AG › CL`. Go limit reached/near removes only paid `OpenCode` (FR stays); stated free-quota/rate-limit problem removes FR; stated OpenCode shortfall (A1-OC) bars FR from taking the badge (prints without it).
<!-- /rule:FR2 -->

<!-- rule:GM1 -->
**GM1 · Gemini slot.** Gemini 4 Argon (`opencode-go/gemini-4-argon`, not trained on; Google deprecated API 15 Dec — Go equivalence unverified) is open by default; its monthly limit, USD 15 (Go console, 3 Dec 2026), is a weight on the shared allowance (CAP1): a request draws about 23× a MiMo-V2.6-Pro one and the whole allowance spent on Argon buys about 12 real agent tasks (~8.3% share), so it never takes a slot at `D ≤ 2` with `R ≤ 2`. In the right-hand column (`D = 3` or `R = 3`) it is `#1`, effort `high`, on `agentic-code`, `terminal-tool`, `deep-reasoning`, `research-synthesis`, `workflow-automation` and `science` — the rows where independent evidence puts it above the routable tier — and the row's former `#1` becomes `#2`. After an OpenCode shortfall at `D = 2` with `R ≤ 2` it is `#2` on the same rows (Rule A1-OC); at `D = 3` or `R = 3` it is already `#1`. If it errors or is overloaded, run the row's other model.
<!-- /rule:GM1 -->

Rows 12–16, 18, 20, 22, 23, 25 and 26 are rated but
never emitted; tier **P** only through A1-OC (which names no row-20, 22 or 23 model) — if a task already runs on one, name the routable model that replaces it. **Never selected** (legacy, preview, unmeasured or free-and-unmeasured): GPT 5.6 Luna,
GLM-5.2, MiMo-V2.5 (+ Pro, Free), Muse Spark 1.2, MiniMax M3.1 Flash, Hy4 Preview,
LongCat-2.0, LongCat-2.5, Hy3, Beam Free, Beam Contributor, Iceman Contributor Free, LongCat 2.5 Free, Hy4 flash Free, SubQ Savant 1.4 Free,
Big Pickle, Tidepool Alpha Free, Seaglass Alpha Free, Iceman Free, Flint 1.1 Free, Jev 1.13, Jev 1.14, Jev 1.16, GLM-5.3 Fast, Kimi K3.1 Pro Fast, DeepSeek V4.1 Flash 1214 Fast, Gemini Decision 2, Nemotron 3.5 Lightning / 3.5 Super VL
Free (details: `opencode-benchmarks.md` §29.3, §37). Model ids: `opencode-go/<id>` (Zen free twins `opencode/<id>`).

---

## Effort levels

### Claude

| Level | What it does |
|---|---|
| `low` | Short, well-scoped work that needs no intelligence |
| `medium` | Cost-sensitive work. **API default** on Opus 5.6, Sonnet 5.6 and Haiku 5.5; the **Claude Code and apps default** (`medium`) on Fable 5.2, Opus 5.6, Sonnet 5.6 and Haiku 5.5 |
| `high` | **API default** on Fable 5.2 |
| `xhigh` | Deeper reasoning. 30 min+ agentic/coding work |
| `max` | Deepest reasoning. Over-thinking risk. Only through Rule M1 |
| `ultracode` | **Not a level.** A Claude Code toggle: plans a dynamic workflow for every substantive task, at whatever effort the session runs. Written as a flag after the effort |

1. **`ultracode` is a Claude Code toggle, not a model effort level** (independent of effort since
   v2.1.284): it needs dynamic workflows on and a model with `xhigh`, and is **session-wide**, so
   limits drain faster. A single task can use the prompt keyword `ultracode:` instead. Only `--effort ultracode` also sets `xhigh`.
2. **Haiku 5.5 has effort** (`low`…`max`; thinking always on in Claude Code). The router writes only
   `low` or `medium` (Rule E8).
3. Effort is a behavioural signal, not a token budget. Defaults differ by surface (see table above) and Sonnet 5.6's
   rungs are recalibrated, so the written effort is always explicit.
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
| GPT 6 Luna | `none` … `max` | `low` (latency row) · `max` (`D ≥ 2`) |
| Muse Ember 1.1 | `minimal` … `max` | `D ≤ 1` `low` · `D ≥ 2` `max` |
| Muse Spark 1.3 Contributor | `minimal` … `xhigh` | `xhigh` (NC1 only) |
| Claude Haiku 5.5 | `low` … `max` | never emitted (Rule E9) |
| MiniMax M3.1 Flash · MiniMax M4 | `low` … `max` | never emitted (never selected · tier P) |
| Hy4 · Hy4 flash | `none` · `high` | `high` (Hy4; Hy4 flash never emitted) |
| Step 5 | `low` … `max` | never emitted (no pair slot; AA unlabelled) |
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
| **Biology-adjacent R&D:** genomics, protein/chemistry-heavy pipeline, bio-CTF | Deciding | **Fable 5.2**, effort `high` (fixed; D table does not raise it; separate weekly limit) — with Life Sciences Verification Program access, **Mythos 5.2**. Biology classifiers may fall back to Opus 5 and refuse later flagged requests (Step 7; same on Opus 5.6) |
| **1000+ files / whole-codebase scale** | Deciding | **Opus 5.6**, effort ← D table (`xhigh` at D=3, `high` at D=2, D≤1 `low`/`medium`; `max` only under M1; `ultracode` as a flag when the session runs over 30 minutes) — scale gate, not a classifier carve-out, so a mechanical 1000-file rename stays at its own D rung |

### OpenCode arm

| Condition | Kind | Result |
|---|---|---|
| **Offensive security** (same definitions) | Deciding | **"use Claude"** — the only open-model offensive evidence is vendor-reported and no pool model's safeguards are verified. No OpenCode models on the line |
| **Biology-adjacent R&D** | Deciding | **"unverified — use Claude"**, no model |
| **Computer-use (GUI driving)** | Deciding | **"unverified — use Claude"** — no independent OSWorld row exists for any pool model |
| **Claude-only tool gate** (TG1) | Deciding | **"use Claude"** — Claude-only means; no models even after a shortfall |
| Context > 500k tokens | Eliminating | **Grok 4.7 removed** |
| Task needs **image input** | Eliminating | **GLM-5.3 removed** (text-only) |
| Task is **factual recall / research-synthesis** | Eliminating | **Models with AA-Omniscience v1.1 hallucination > 60% at emitted rung** (nearest published if unpublished) removed: Hy4 flash 92.4%, Hy4 89.1%, GPT 6 Luna 79.35%, DeepSeek V4.1 Flash 64.2% (`high` 61.2%), MiMo-V2.6-Pro 60.22% (`opencode-benchmarks.md`) |
| Work is **confidential** — the default for this user (company code, data, plans) | Eliminating | **Muse Spark 1.3 Contributor removed** (trains on prompts; Contributor/Free training endpoints are never selected). Lifted only by Rule NC1 |
| Sub-second latency / high-volume bulk (one labelling or parsing job applied to hundreds of items — redoing such a batch included) | Deciding | **DeepSeek V4.1 Flash #1 · GPT 6 Luna #2**, effort `low` |

<!-- rule:TG1 -->
**TG1 · Claude-only tool gate.** Fires when the work itself must run on Claude-only means, not merely be about Claude: (a) launching, testing or comparing **on** a Claude model Go does not serve — Sonnet 5.6, Opus 5.6, Opus 4.8, Fable 5.2, Mythos 5.2 (Go serves Claude Haiku 5.5 only, 19 Nov) — e.g. fresh Claude subagents through the Agent tool or a cold eval run on them; or (b) a Claude Code-only mechanism the user names as the tool (Agent-tool fan-out, `ultracode` runs, `/ultrareview`, the preview tools). A browser screenshot or visual check with no such mechanism named is browser work (BR1), not TG1. Either gate (computer-use, or this one) fires when any phase needs its means — even a small sub-phase, such as driving the app with preview tools and reading screenshots; it need not be the dominant tag. Writing or debugging a file *about* Claude (a SKILL.md, a prompt, an SDK integration that runs elsewhere), asking which model, or Claude as topic do **not** fire it. Then: `OpenCode: use Claude — <reason, ≤ 25 words>`, `OpenCode Free: use Claude — same gate`, no models even after a shortfall (A1-OC); the Claude line scores normally and takes the badge.
<!-- /rule:TG1 -->

<!-- rule:NC1 -->
**NC1 · non-confidential unlock.** Only when the user says the work is non-confidential or personal: models that train on prompts — **Muse Spark 1.3 Contributor** (USD 60 cap) — return to the pool (VR1 still keeps it out of the pairs on data: it has no Omniscience v1.1 row and the pool orders on v1.1), and Antigravity opens if `AG-OPT` is `unconfirmed`. Never infer non-confidentiality from the prompt's tone.
<!-- /rule:NC1 -->

### Antigravity arm

<!-- rule:AG1 -->
**AG1 · Antigravity line.** The router only recommends, so the Antigravity line never reads as if the prompt cannot run there: it always names the arm's best model and rung — the AG2 pick for the prompt's row, depth and rung rules (no capability row, as in offensive security: the `anything else` cell). One exception, **TG1** (the work needs Claude-only means Antigravity cannot start, e.g. fresh Claude subagents through the Agent tool): `Antigravity: use Claude — <reason, ≤ 20 words>`. Every other former decline prints the pick plus ` — not recommended: <true reason, ≤ 12 words>`: offensive security, biology-adjacent R&D and `AG-OPT` `unconfirmed` say `no verified evidence`; desktop computer-use follows BR1; `latency-volume` (no first-token row) and a context over 512k name the limit (Neon's 512k in-harness cap; Carbon's and Hydrogen's are n/p). Google uses Antigravity interactions to improve its products and its staff may read them (Terms §5; opt-out in Settings), so confidential work — the default — is not recommended **while `AG-OPT` is `unconfirmed`**; `AG-OPT: confirmed` (the user says data use is switched off — the shipped value) or Rule NC1 lifts it; never infer either from tone. A line marked not recommended cannot take the badge and leaves the CF1 comparison like a declining arm.
<!-- /rule:AG1 -->

<!-- rule:BR1 -->
**BR1 · browser or desktop.** Computer-use splits in two; OpenCode stays gated on both. **Browser** (drive a web page, screenshots, visual check): Antigravity prints the plain AG2 pick, never ` — not recommended`, and competes for the badge. When browser work is the dominant tag, no comparable benchmark rates both arms, so they tie at every `D` and `R`: the fixed order gives **Antigravity**, and `Evidence:` says `tie` and `no comparable benchmark`. When it is only a phase, the dominant tag's row decides without the two OpenCode arms (`D ≤ 1`: the same tie). Condition: a personal Google account and an up-to-date app; business accounts have no built-in browser agent (Step 7 rule 18). **Desktop** app, alone or mixed with a browser: ` — not recommended: no official desktop control`; Claude takes the badge.
<!-- /rule:BR1 -->

AG-OPT: confirmed

> **Context > 512k tokens:** Antigravity marks the AG2 pick ` — not recommended` (Neon 512k cap, AG1).

> **Defensive security is not gated on either arm, at any scale** ("audit 180 services for auth-bypass, no exploits"); only exploit/PoC generation is.
>
> **Frontier scale = file count (1000+) only** (100–999 is `W=3`); gates **Claude only** — OpenCode scores 1000+ normally (check context > 500k).
>
> **Stated access opens Mythos 5.2 without penalty:** with Cyber or Life Sciences Verification Program access, compare Mythos 5.2 normally in Step 6.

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
| **computer-use** | drive a browser or desktop GUI, click through an app, screenshots | OSWorld (⚠️ version + scoring mode) — gated on OpenCode; browser vs desktop: BR1 |
| **science** | genomics, chemistry, physics, research engineering, lab pipelines | Terminal-Bench-Science 0.1 · CritPt v2 · HLE-Diamond · SciCode (under review) |
| **workflow-automation** | wire up business workflows, integrations, multi-tool orchestration | AutomationBench-AA · Zapier 1.5.3 pass^5 · ITBench · EnterpriseOps-Gym |
| **doc-data-understanding** | scanned documents, PDFs, charts, tables, multimodal extraction | AA GDP.pdf (one independent row) |
| **parallel-independent** | 3+ targets or strands that proceed unaware of each other and merge at the end | *inert* |
| **orchestration** | three or more distinct phases in one session (Rule O1) | *product mechanism:* `ultracode` (Claude) |
| **latency-volume** | an explicit **first-token requirement**: sub-second, real-time, autocomplete, voice, "while the user waits". Bulk labelling or parsing that nobody waits on is **not** this tag — it has no dominant tag and falls to the `D ≤ 1` price tie-break | first-token time (DeepSeek V4.1 Flash 1214: 0.81 s TTFT, 27.39 s first answer token; none for Haiku 5.5) |
| **instruction-following** | rigid format/schema compliance | never dominant on its own |

> Cybersecurity: **offensive** is a Step 1 gate. Defensive hunting is `deep-reasoning` plus `agentic-code`/`terminal-tool` at scale; workflow conflict-resolution/rollback designs stay `workflow-automation` alone (add `deep-reasoning` only for a proof, new algorithm or derivation); software reconciling module requirements stays `agentic-code` alone.
>
> `parallel-independent` is **inert**: route by the underlying tag.
>
> `orchestration` is a tag only when **O1** fires; UC1's *width* limb (`W=3 ∧ D≥2`) is breadth, not phase sequencing.
>
> **AA anchors after Index v5 (27 Oct 2026).** One version per figure — Index v4.3.2 or a single benchmark row; comparable/replaced lists live in `opencode-benchmarks.md` §14.5 (Arena Agent is relative to day's average; SciCode is under review, backs no clean cell).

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
> **W counts units examined or acted on, not raw token/page volume.** A large
> corpus read for one deliverable (e.g. 900 pages across 3 filings) is **C**,
> not W: `C=3, W≤1`. `W=2` needs 6–99 units individually mapped or changed;
> `W=3` needs 100+ changed or each needing judgement (a 180-service audit).

### C — Context synthesis

`0` Self-sufficient · `1` A few small files · `2` A medium codebase/docs ·
`3` A large corpus (hundreds of pages, a huge codebase, a long chat history)

---

## Step 4 — Candidate model × effort, per arm

Model selection is by **intelligence need** (D, C) and the capability profile —
risk does not raise the model, it raises human oversight.

### Claude

**Model + effort ← D and dominant row (iteration-70, S-B2).** `C` never raises
the model on its own. `knowledge-work` and `long-context` stay on Sonnet;
every other row is Opus at `D=2` (`low`) and `D=3` (`high`) — except the
flagship list at `D=3`, which is Opus `xhigh`.

<!-- rule:H1 -->
**H1 · Haiku 5.5.** Haiku 5.5 is the Claude pick when `R ≤ 1` and `C ≤ 1` and the dominant capability is not `research-synthesis` and one of these holds: `D = 0` and `W = 0`; or `D = 1` and `W ≤ 1` and the dominant capability is `instruction-following`, `latency-volume`, or none of the tags fits (a summary, a reformat, a translation, a label, a rewrite or an answer from text the user provides). Effort is `low` at `D = 0` and `medium` at `D = 1`, never higher.
<!-- /rule:H1 -->

> Exclusions = where Haiku (High) trails Sonnet 5.6 (High) widely (figures: `reference.md` §31). Summaries, labels and rewrites stay on Haiku.

| Condition | Model |
|---|---|
| Rule H1 holds | **Haiku 5.5** |
| `D ≤ 1` (H1 not met) | Sonnet 5.6 (`low` at D=0, `medium` at D=1) |
| `D = 2`, `knowledge-work` / `long-context` | Sonnet 5.6 `high` |
| `D = 2`, other rows | Opus 5.6 `low` |
| `D = 3`, `knowledge-work` / `long-context` | Sonnet 5.6 `xhigh` |
| `D = 3`, flagship list (build/drive) | Opus 5.6 `xhigh` (`max` only under M1) |
| `D = 3`, other rows; `D = 3` analysis on a flagship tag | Opus 5.6 `high` |

> **The flagship list** (`D=3` only): `agentic-code` · `terminal-tool` ·
> `deep-reasoning` · `science` · `computer-use` · `workflow-automation` — **and
> only where the task builds, changes or drives the artefact** (a bisect or a reproduction run drives it)**.**
>
> **Reading, reviewing, auditing or answering-from-code at `D=3` on a flagship
> tag is analysis: Opus 5.6 `high`, not `xhigh`.** Scale still changes `W`
> (and `ultracode`), not the rung.

**Effort ← D** (Claude) is the table above — model and rung move together
(S-B2). `ultracode` then floors the rung at `high` (Rule UC1).

<!-- rule:M1 -->
**M1 · `max`.** Emit `max` only when `D = 3` and `R = 3` and the model is a flagship (Opus 5.6 / Opus 4.8 / Fable 5.2 / Mythos 5.2) and the difficulty is one indivisible novel-design or formal decision. Otherwise `xhigh`.
<!-- /rule:M1 -->


**Escalation — a model change, never an effort change.** The user says the work
is critical, must not be under-resourced, or that an earlier run fell short →
**Sonnet 5.6 → Opus 5.6**, same rung. Do *not* crank the mid tier instead: Rule E1
shows its top rung loses on index and cost to the next tier.

<!-- rule:H2 -->
**H2 · Haiku escalation.** When the user says an earlier Haiku 5.5 run fell short, or asks for more care on work H1 would give Haiku, the Claude line is Sonnet 5.6 at its own `D` rung (`low` at `D=0`, `medium` at `D=1`). Haiku's effort is never raised instead.
<!-- /rule:H2 -->
<!-- rule:A1 -->
**A1 · frontier rung.** When the user states that an earlier flagship-tier run at `xhigh` fell short, the Claude line becomes Opus 5.6 at `max` (flagship list only). When an Opus `max` run also fell short and the dominant capability is `deep-reasoning` or `science`, it becomes Fable 5.2 at `max` (separate weekly limit; Step 7 rule 2 exception). A long or unattended session is not that statement.
<!-- /rule:A1 -->

> Opus 5.6 leads Fable 5.2 at the written rungs on II, TB 4.1, FrontierCode-AA 2.0, AutomationBench-AA, TB-Science and Omniscience index/hallucination and on USD/task; Fable `max` is ahead on HLE-Diamond, CritPt, GDPval-AA and AA-Briefcase rows (`opencode-benchmarks.md` §42) — hence Opus `max` first, Fable `max` only for deep-reasoning/science.

#### Claude arm modifiers

<!-- rule:O1 -->
**O1 · orchestration load.** `O = high` when the session must run three or more distinct phases, where a phase is a stretch of work that produces a different kind of deliverable and whose output is consumed by a later phase. The phases that count are research, implementation, independent verification, packaging, data or schema migration, documentation that a later phase works from, and triage. The whole edit-run-repair implementation loop is one phase: tests you write for your own change, the repo's own checks run on it (build, lint, CI, an e2e or eval suite, fresh-agent eval runs included) and the docs, README, changelog or mirrored copies that describe it are all inside it. Standing up a new environment, loading its data and smoke-testing the live environment are three phases (migration, independent verification of a running system); deploying your own change to an environment that already exists is not.
<!-- /rule:O1 -->


<!-- rule:UC1 -->
**UC1 · `ultracode`.** Emit `ultracode` when the estimated duration is over 30 minutes and either `O = high` or (`W = 3` and `D >= 2`) and the difficulty is not one indivisible chain. Write it as a flag after the effort, `effort: <level> · ultracode`, where the level is the Effort ← D rung with a floor of `high` and a ceiling of `xhigh` (on Fable, ceiling `high` per E12, so `high · ultracode`). Never on Haiku 5.5.
<!-- /rule:UC1 -->


<!-- rule:SUB1 -->
**SUB1 · read-only exploration split.** On Sonnet 5.6 or Opus 5.6 (`D>=2`, `R<=2`, `W>=2`, `C>=2`), if `agentic-code`, `long-context` or `research-synthesis` dominates with a read-only exploration phase (find, read, map, summarise, no edits), append ` · subagents: Haiku 5.5 medium` (E8). Never at `D<=1`, `R=3`, `opusplan`, or for edits, diagnosis, verifying edited artefacts or judgement; main keeps those.
<!-- /rule:SUB1 -->

#### `opusplan` — plan/execute model split

**Claude Code only.** Overrides the Opus 5.6 branch when all three hold:

1. `max(D,C)=3 ∧ D=3` ∧ the dominant capability is **`deep-reasoning`** — the
   same tag that put the task on Opus 5.6 in the first place. Not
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
**derived by Rule VR1** from `opencode-evidence.json`; Rule GM1 puts Gemini 4 Argon on top of the right-hand column on its six rows
— tier P is not in this table.

Each row's `#1` / `#2` are the **VR1 selection over the row's independent anchors
(`opencode-evidence.json`)** — perf ÷ share_eff, tie band 1.5
(`scripts/derive_opencode_rows.py` reproduces every cell) — not one benchmark.

| Dominant capability | `R ≤ 2` → `#1` · `#2` | `D = 3` or `R = 3` → `#1` · `#2` | Free (FR2) | Evidence (VR1 / FR2) |
|---|---|---|---|---|
| **any tag, `D ≤ 1`** | DeepSeek V4.1 Flash · Muse Ember 1.1 | same | Muse Ember 1.1 Free | VR1 on Index v5.1; factual recall (>60% hall) → Ember · GLM-5.3-Flash |
| `agentic-code` | Muse Ember 1.1 · DeepSeek V4.1 Flash | same | Muse Ember 1.1 Free | TB 4.1, Vals TB 4.0, DeepSWE, FrontierSWE, FC 2.0 (§29, §37); GM1 Argon `#1` right |
| `terminal-tool` | Muse Ember 1.1 · DeepSeek V4.1 Flash | same | Muse Ember 1.1 Free | AA TB 4.1 & Vals TB 4.0 (FR2 tie <1.5 → Ember); GM1 Argon `#1` right |
| `deep-reasoning` | DeepSeek V4.1 Flash · Muse Ember 1.1 | same | Muse Ember 1.1 Free | HLE-D, CritPt v2, ARC-AGI-2 (FR2 tie <1.5 → Ember); GM1 Argon `#1` right |
| `knowledge-work` | MiMo-V2.6-Flash · DeepSeek V4.1 Flash | GLM-5.3 · DeepSeek V4.1 Flash | Muse Ember 1.1 Free | GDPval-AA & AA-Briefcase (FR2 tie <1.5 → Ember Free) |
| `workflow-automation` | DeepSeek V4.1 Flash · Muse Ember 1.1 | same | Muse Ember 1.1 Free | AutomationBench-AA & tau2-bench (FR2 tie <1.5 → Ember); GM1 Argon right |
| `long-context` | GLM-5.3-Flash · DeepSeek V4.1 Flash | GPT 6 Luna · DeepSeek V4.1 Flash | Muse Ember 1.1 Free / DeepSeek V4.1 Flash 1214 Free | AA-LCR & MLCR-AA (Free: left Ember, right DeepSeek; >200k ctx → Ember Free) |
| `research-synthesis` | Muse Ember 1.1 · GLM-5.3-Flash | Muse Ember 1.1 · GLM-5.3 | Muse Ember 1.1 Free | Omniscience v1.1 only (>60% hall removes DeepSeek); GM1 Argon `#1` right |
| `science` | DeepSeek V4.1 Flash · Muse Ember 1.1 | same | Muse Ember 1.1 Free | HLE-D, CritPt v2, TB-Science (FR2 tie <1.5 → Ember); GM1 Argon `#1` right |
| `doc-data-understanding` | Muse Ember 1.1 · DeepSeek V4.1 Flash | same | Muse Ember 1.1 Free | GDP.pdf (FR2 tie <1.5 → Ember Free) |
| `latency-volume` | DeepSeek V4.1 Flash · GPT 6 Luna | same | DeepSeek V4.1 Flash 1214 Free | 230 / 147 tok/s (`low`; Ember TTFT 22.5 s fails sub-second) |
| `orchestration`, `parallel-independent` | by the *underlying* tag | | by the *underlying* tag | `ultracode` lives on the Claude line |
| anything else | DeepSeek V4.1 Flash · Muse Ember 1.1 | same | Muse Ember 1.1 Free | Index v5.1: DeepSeek 37.7 · Ember 37.1 |

**Two dominant tags:** `#1` from the row whose tag decided the badge (if both cells fell
to efficiency, PO1); `#2` = the other row's `#1` (its `#2` if that is the same model); with Argon at `#1` (GM1), PO1 picks `#2`.

<!-- rule:PO1 -->
**PO1 · pair order.** Each row's pair and its order come from Rule VR1, derived in `scripts/derive_opencode_rows.py`. With two dominant tags, `#1` comes from the row whose tag decided the badge (if both rows' cells are ties, the more cap-efficient of the two rows' `#1`s goes first); `#2` = the other row's `#1` (its `#2` if that is the same model). With two dominant tags and Argon at `#1` (GM1), `#2` is the more cap-efficient of the two rows' former `#1`s, whichever row decided the badge. Cap-efficient means the higher raw `tasks/mo`, never the floored `share_eff`. This orders the pair only — the badge follows CF1.
<!-- /rule:PO1 -->

<!-- rule:CAP1 -->
**CAP1 · shared allowance.** Go's paid models share one allowance, counted over 5-hour, weekly and monthly windows; a model's monthly limit is its weight on it. The USD 15 budget models (MiMo-V2.6-Pro, GPT 6 Luna) are kept for `D ≥ 2`; `D ≤ 1` goes to the USD 60–100 Flash tier (`latency-volume` exempt). Switching paid models never gets past a Go limit: when the user says one is reached or near, keep the pair, say in `Evidence:` that the allowance is shared, and name what helps — the `OpenCode Free:` line (FR2), Extra Usage (paid from credit) or the Claude line. Only paid OpenCode leaves the badge comparison (zero-allowance FR stays, CF1 b).
<!-- /rule:CAP1 -->

<!-- rule:A1-OC -->
**A1-OC · escalation rung.** When the user states that an earlier OpenCode run fell short, `#2` becomes the premium model with the best consensus for the dominant capability — **GLM-5.3** for `agentic-code`, `terminal-tool`, `workflow-automation` and `research-synthesis` (on the `agentic-code` and `research-synthesis` right-hand columns where Argon is already `#1`, `#2` stays the row's former `#1` or GLM-5.3; no other premium model is named for that family); **Kimi K3.1 Pro** for `deep-reasoning`, `science`, `long-context` and `doc-data-understanding` (Kimi K3 has no AA v5 row, so there is no same-version comparison and `Evidence:` says `low-confidence`); **Qwen3.8 Max** for `knowledge-work` — except that **Gemini 4 Argon** takes `#2` on the six GM1 rows at `D = 2` with `R ≤ 2` (at `D = 3` or `R = 3` it is already `#1`), and **Grok 4.7** comes in elsewhere — and `Evidence:` names its cost (share of the monthly allowance per real agent task: about 10% for Kimi K3 and Qwen3.8 Max, Grok about 25%, Argon about 8.3%; Kimi K3.1 Pro about 2.5%). After a shortfall at `D ≥ 2` on `agentic-code`, `terminal-tool`, `deep-reasoning` or `knowledge-work` a cell whose first arm is OpenCode or OpenCode Free moves its badge to Claude — whatever the task's own depth; FR cannot take the badge after an OpenCode shortfall either (FR2 d, prints without it); where Antigravity or Claude already leads, the shortfall changes nothing — and `Evidence:` carries no `low-confidence`, because the earlier run already showed the task is harder than the OpenCode pair handles; at `D = 3` also say the Claude line is stronger.
<!-- /rule:A1-OC -->


#### OpenCode Go — effort for each model

Use the variants table under *Effort levels*. **DeepSeek V4.1 Flash, GLM-5.3,
GLM-5.3-Flash and Muse Ember 1.1: `D ≤ 1` `low` · `D ≥ 2` `max`.** Every other model
has one rung to write (Gemini 4 Argon: `high`).

### Antigravity — Step 4-AG

<!-- rule:AG2 -->
**AG2 · Antigravity line.** One Gemini model, one rung, matching the Claude line's depth classes (AA Index v5.1, 22 Dec 2026: Helium `high` 49.8 ~ Sonnet 5.6 `high` 54.2; Carbon `high` 55.1 and Neon `xhigh` 59.1 ~ Opus 5.6 `xhigh` 62.0). `D ≤ 1`: **Helium** `low` (`D ≤ 1` follows the depth rule without a capability comparison). `D = 2`: **Helium** `high`, except `research-synthesis`, `doc-data-understanding` and `long-context`: **Hydrogen** `high` (Helium MLCR is n/p). `D = 3`: the best of **Carbon** `high` and **Neon** `xhigh` by perf (as in CF1) over the row's anchors at those rungs; within the 1.05 band the higher perf wins — except `knowledge-work`: **Helium** `xhigh`. `scripts/derive_antigravity_rows.py` derives each cell. The picker also lists Opus 5.5 and Sonnet 5.5, but their rungs have no verified mapping to AA's and that bucket drains fast, so the arm never writes a Claude model. Quota shows as percentages only, so no share is computed. Two dominant tags: the row that decided the badge.
<!-- /rule:AG2 -->

<!-- rule:SUB3 -->
**SUB3 · Orchestrator on the Antigravity line.** Append ` · Orchestrator: planner Neon high, executor Helium high` on `opusplan` tasks (Step 4) and whenever the line names Gemini 4 Carbon or Neon with no ` — not recommended` (D = 3, AG2). Helium/Hydrogen/TG1 lines get none. Model/rung unchanged (AG2). Vendor statement only: a larger planner with a faster executor (Settings > Models > Orchestrator; no independent benchmark).
<!-- /rule:SUB3 -->

`D ≤ 1`, any tag: **Helium** `low`. `orchestration` and `parallel-independent`: the underlying tag.

| Dominant capability | `D = 2` · `high` | `D = 3` · top rung |
|---|---|---|
| `agentic-code` | Helium | Neon |
| `terminal-tool` | Helium | Carbon |
| `deep-reasoning` | Helium | Carbon |
| `knowledge-work` | Helium | Helium |
| `workflow-automation` | Helium | Neon |
| `long-context` | Hydrogen | Neon |
| `research-synthesis` | Hydrogen | Carbon |
| `science` | Helium | Carbon |
| `doc-data-understanding` | Hydrogen | Carbon |
| anything else | Helium | Neon |

---

## Step 5 — Evidence, equivalence, efficiency

**Comparable only if** benchmark, version, harness, tools, scaffold and effort all
match — else `not directly comparable`. AA Index versions never mix (frozen pool `II`
v5.1, never compared); vendor tables never pool with AA; the official Terminal-Bench 4.1 board (per-vendor agent harnesses, Claude only at `max`) is a within-arm sanity check only (never a CF1 cross-arm anchor); AA's Coding Agent Index is a harness ×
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

- **E1** Never emit `Sonnet 5.6 · max` (59.1, USD 7.89/task); escalate to `Opus 5.6 · xhigh` (62.0, USD 3.48) — Opus leads index and reasoning, cheaper; Sonnet `max` ahead only on Briefcase, GDPval and hallucination.
- **E3** `max` over `xhigh` on Opus 5.6 buys +2.8 Index (inside the 1.05 band) but >1.05 on TB 4.1, AutomationBench, TB-Science and hallucination at ×3.3 cost → `max` only under M1 (and A1).
- **E5** Open models are the exception: DeepSeek writes `max` from `D ≥ 2` (E7; figures: `reference.md` §30).
- **E6** Dominated, never emitted: `GLM-5.3 · low`, `Kimi K3 · low`, DeepSeek V4 Pro, MiniMax M3, Kimi K2.7 Code, Qwen3.7 Plus, Qwen3.8 Max (except via A1-OC). Grok 4.7 sits above the VR1 share ceiling (A1-OC only; figures: `reference.md` §30).
- **E8** `Haiku 5.5 · xhigh`/`max` is never emitted (Max: II 34, 212k reasoning tokens vs Sonnet 5.6 High 54, 28k): stops at `medium` (H1).
- **E9** Claude Haiku 5.5 is never emitted on Go. Use it on the Claude line.
- **E10** Gemini 3.8 Flash is never emitted; not on Go.
- **E11** Gemini 4 Argon writes `high` only (every GM1/badge figure is `high`; `max` returns HTTP 400; limit USD 15, Go console 3 Dec 2026).
- **E12** Fable 5.2 writes `high`, never `xhigh` (58.05/USD 11.00 vs 58.99/USD 18.26, +0.94, no interval, +66% cost — inside the band; A1 `max` excepted). Opus 5.6 differs (high 61.2 vs xhigh 62.0) and keeps `xhigh`; `max` only through M1/A1.

**Effort rung:** the lowest rung that reaches the capability the task needs; round
down when the next rung is inside the band, never when the low→high gap is real.

---

## Step 6 — `✅ RECOMMENDED AI`

Compare the four lines that name a model — **Claude**, **Antigravity**, **OpenCode `#1`** and **OpenCode Free** (`FR`, Rule FR2) — and mark exactly one ecosystem: the one whose model works best for this prompt (Rule CF1). Quota never sets the badge, and a tie goes by a fixed order, never by price.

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
**CF1 · capability-first badge.** Candidates: Claude, Antigravity, OpenCode `#1`, OpenCode Free (`FR`, FR2) at their run rungs. **(a)** Declining (Step 1), `none usable` (FR2), not-recommended (AG1) or context-short arms drop out; one arm left takes the badge (MECH1 and `D ≤ 1` still apply). **(b)** A user-stated reached/near limit removes that arm (its line prints without the badge) and `Evidence:` names it; a stated Go limit removes only paid `OpenCode` (zero-allowance FR stays), while a stated free-quota/rate-limit problem removes FR. **(c)** On the row's Step 2 anchors (B1) published by ≥ 2 candidates at those rungs, same version only, score each against the best (Elo `2 ÷ (1 + 10^((best − m)/400))`, lower-better best ÷ score; non-ratio indices excluded); perf = mean ratio. A candidate takes the badge only on a pairwise clean lead: perf ≥ 1.05 × every other AND against every other rated candidate, ≥ 2 agreeing anchors (BD1) that rate both, with no shared anchor led by that rival by 1.05. At `R = 3`, a single unopposed measurement (every rival trailed on ≥ 1 shared anchor by 1.05, none opposing) still decides (`low-confidence`). Where FR and OpenCode `#1` run the exact same model and rung, FR inherits the twin's mark directly in front of OC. **(d)** Within 1.05, an unrated candidate, or lacking ≥ 2 shared agreeing anchors against any rival at `R ≤ 2` (or disagreeing at `R = 3`), ties: fixed order OpenCode Free, OpenCode, Antigravity, Claude; `Evidence:` says `tie` and names any single-anchor leader in ≤ 12 words (e.g. "Hydrogen leads TB 4.0 alone"). **(e)** A stated shortfall sends the badge from the arm that fell short to the Claude line (OpenCode: Rule A1-OC, which also bars FR from taking the badge); a Claude shortfall escalates Claude (Step 7 rule 2), n/p at the new rung, so the badge goes to the first other arm of the cell's order with its mark.
<!-- /rule:CF1 -->

<!-- rule:TL1 -->
**TL1 · trail guard (D = 3).** At D = 3 (any R), a rated arm with perf < best / 1.5 cannot take the badge by fixed order or single-anchor tie; order runs among arms within 1.5× of best, marks unchanged (`=`, `†`). Unrated arms and D ≤ 2 unchanged. Evidence: `<arm> trails by more than 1.5x`.
<!-- /rule:TL1 -->

<!-- rule:SUB4 -->
**SUB4 · suffixes decide nothing.** A `subagents:` or `Orchestrator:` suffix is a quota or mechanism hint only and decides nothing: CF1 perf, ties, the badge and `Evidence:` ignore both, `Evidence:` never cites them as a reason, and no suffix replaces a line's model or rung. No independent quality measurement exists; only documented behaviour may carry a suffix.
<!-- /rule:SUB4 -->

**Order:** (1) hard gate or context window — CF1 a; (2) a stated limit — CF1 b; (3) MECH1; (4) the table — CF1 c–d + TL1; (5) a stated shortfall — CF1 e. **Two dominant tags:** read both rows; the stronger first stage decides (a clean lead, then a `†` lead at `R = 3`, then a `=` tie; equal: the fixed order between the two first arms), and a MECH1 row yields to a clean lead in the other row.

**Rows are read at the rung each line runs** (Step 5): Claude — S-B2 above (Sonnet 5.6 at `D ≤ 1` and on knowledge-work/long-context; Opus 5.6 `low` at `D = 2` elsewhere, `high` at `D = 3` off the flagship list and in `D = 3` analysis on a flagship tag, `xhigh` on the flagship list, `max` under M1); Antigravity — AG2; OpenCode — its written rung. A row published only at another rung (AA's default Max listing, Arena Agent, Vals without a rung) is n/p. `scripts/derive_badges.py` derives every cell and `opencode-benchmarks.md` §31 holds the numbers.

### Badge table

| Dominant capability | `D = 2`, `R ≤ 2` | `D = 2`, `R = 3` | `D = 3`, `R ≤ 2` | `D = 3`, `R = 3` | Anchors (B1) |
|---|---|---|---|---|---|
| `agentic-code` | CL › AG › FR = › OC | CL › AG † › FR = › OC | CL › AG › FR = › OC | CL › AG › FR = › OC | TB 4.1 · FrontierCode-AA 2.0 |
| `terminal-tool` | FR = › OC = › AG = › CL | CL † › OC = › AG † › FR | AG = › FR = › OC = › CL | AG = › CL † › OC † › FR | TB 4.1 |
| `deep-reasoning` | CL › AG › FR = › OC | CL › AG † › OC › FR | CL › AG › OC › FR | CL › AG › OC › FR | HLE-Diamond · CritPt v2 |
| `knowledge-work` | FR = › OC = › AG = › CL | FR = › OC = › AG † › CL | AG = › FR = › CL › OC | AG = › CL † › FR † › OC | AA-Briefcase · GDPval-AA |
| `workflow-automation` | AG = › OC = › FR = › CL | AG = › OC = › CL † › FR | AG = › FR = › OC = › CL | AG = › CL † › OC † › FR | AutomationBench-AA |
| `long-context` | FR = › OC = › AG = › CL | FR = › OC = › AG = › CL | FR = › OC = › AG = › CL | FR = › OC = › AG = › CL | MLCR-AA |
| `research-synthesis` | FR = › OC = › AG = › CL | FR = › OC = › AG = › CL | OC = › AG = › FR = › CL | OC = › AG = › FR = › CL | Omniscience accuracy · Omniscience hallucination |
| `science` | CL › AG › FR = › OC | CL › OC = › AG › FR | CL › AG › OC › FR | CL › AG › OC › FR | HLE-Diamond · CritPt v2 · TB-Science |
| `doc-data-understanding` | FR = › OC = › AG = › CL | FR = › OC = › AG = › CL | FR = › OC = › AG = › CL | FR = › OC = › AG = › CL | GDP.pdf |
| `computer-use` (browser) | AG = › CL | AG = › CL | AG = › CL | AG = › CL | none comparable (BR1) |
| anything else | FR = › OC = › AG = › CL | CL † › AG † › FR = › OC | AG = › CL = › FR = › OC | AG = › CL † › FR = › OC | Index v5.1 |

`FR` OpenCode Free · `OC` OpenCode · `AG` Antigravity · `CL` Claude. **First arm takes the badge** (right-hand column of the six GM1 rows already reflects Argon `#1` `high`); later arms are what remains when one drops out (CF1 a, b; masking exceptions in `scripts/derive_badges.py` `check_derived`: without Claude `knowledge-work D=2,R=3` gives AG, `research-synthesis D=2` gives AG (R≤2) / OC (R=3), `terminal-tool D=3,R≤2` gives FR, `workflow-automation D=2/D=3,R≤2` gives FR; without AG/OC `knowledge-work D=2,R=3` gives CL/AG; in the analysis variant `agentic-code D=3,R≤2` without Claude/AG gives AG/CL). `†`: `R=3` single unopposed lead (`low-confidence`); `=`: tie (`tie`, name single-anchor leader in ≤ 12 words); unmarked: clean lead (last arm unmarked). **`D=3` read-only analysis on a flagship tag** (Opus 5.6 `high`): first arm changes only on `deep-reasoning` (both R: AG `=`), `workflow-automation D=3,R≤2` (FR) and `agentic-code D=3,R≤2` (FR); `agentic-code`/`workflow-automation D=3,R=3` change only the leading mark (§31 Variants). **`max` under M1** changes the order only on `terminal-tool`/`deep-reasoning D=3,R=3` (CL `†` first); elsewhere it moves no order.

**`D ≤ 1`:** no capability row decides, so the four lines tie: `FR › OC › AG › CL` (Haiku 5.5 included). **`latency-volume`** (first-token bound): `FR › OC › CL` (Antigravity not recommended, AG1); the fixed order decides, so `Evidence:` says `tie`. **`orchestration`, or `opusplan`:** `CL` (MECH1; with Claude out, read the underlying tag's row).

`Evidence:` names ≤ 2 signals (leading arm, anchor(s) from the table's last column, `tie` or `low-confidence` as marked, and any arm that dropped out). Quote a figure only when printed here — never invent one. All arms gated alike or Step 0 blocked → no badge.

---

## Step 7 — Quota-protection and accuracy rules

Rationale in `reference.md` §10.5. **Auto-added lines:** Rules 1, 9, 10, 11, 12, 13, 14, 17 and 18.

1. **R=3 → human-review note** ("Do not apply without human review."). Model and
   effort unchanged. One shared note, not one per arm.
2. **Escalation is a model change, not an effort change** — Claude: Step 4;
   OpenCode: Rule A1-OC; a stated Antigravity shortfall moves the badge to the Claude line (CF1 e) and changes no model. **A1 exception:** an
   `xhigh` shortfall escalates effort to Opus `max`; an Opus `max` shortfall on deep-reasoning/science changes model to Fable `max` (Rule A1).
3. **`xhigh` sits where S-B2 puts it:** Sonnet 5.6 at `D=3` on knowledge-work/long-context; Opus 5.6 at `D=3` on the flagship list (`max` only under M1/A1).
4. **User knowledge:** low/medium on Opus 5.6 is not "waste" — Anthropic
   recommends them "liberally as your primary control for token cost".
5. **No `ultracode` for work under 30 min.** For one-off depth, write
   `ultrathink` into the prompt instead (terminal, v2.1.311+: that turn runs at `xhigh`).
6. **Long-session / MCP warning:** each MCP server injects tool schemas into
   every message (GitHub MCP 27 tools ≈ 18k tokens).
7. **Auto-accept warning:** if R≥2, suggest turning auto-accept off.
8. **Alias safety:** `/model opus` → Opus 5.6 and `/model sonnet` → Sonnet 5.6 on Claude Code v2.1.354+; `/model haiku` → Haiku 5.5 on v2.1.293+.
9. **Data-policy line (auto).** If **Muse Spark 1.3 Contributor** is on the OpenCode line (NC1 only): `Data: Muse Spark 1.3 Contributor trains on your prompts.` Never name Muse Spark when the work is confidential.
10. **DeepSeek line (auto).** If **DeepSeek V4.1 Flash** is on the paid `OpenCode:` line:
    `DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).`
11. **Gemini line (auto).** If **Gemini 4 Argon** is on the OpenCode line:
    `Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on; limit USD 15 (Go console, 3 Dec 2026); if it errors or is overloaded, run the row's other model.`
12. **Ultracode line (auto).** If the Claude line carries `ultracode`:
    `Ultracode: start the prompt with "ultracode:" to run only this task as a workflow — /effort ultracode (v2.1.284+) stays on for the whole session and spends your limits faster. Set the effort above separately; ultracode no longer changes it.`
13. **Subagents line (auto).** If the Claude line carries `subagents:`:
    `Subagents: ask for Haiku 5.5 subagents for the read-only search (model: haiku per call); do not set CLAUDE_CODE_SUBAGENT_MODEL (forces custom subagents, edits included; not Explore). A quota choice, not a quality claim.`
14. **Fable biology line (auto).** If the Claude line is **Fable 5.2** and the
    biology-adjacent gate fired in Step 1:
    `Fable 5.2: its biology classifiers may block research tasks — on the first flagged request Claude Code moves the session to Opus 5, and later biology-flagged requests are refused.`
15–16. Withdrawn (`reference.md` §30).
17. **Free-lane line (auto).** If `OpenCode Free:` names a model:
    `Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.`
18. **Browser line (auto).** If BR1's browser case applies (TG1 not fired):
    `Antigravity browser: needs a personal Google account and app v2.30.0+ (no built-in agent on business accounts); name the model above in the prompt, the browser agent defaults to Gemini Flash.`

### Speed line

Only when the Claude line is `Fable 5.2` and **not** `opusplan` (Opus 5.6 prints no speed line; `Opus 4.8` has no fast mode since 30 Nov 2026):
`⚡ Claude /fast available (up to 2.5x faster; usage credits only, outside plan limits).`

---

## Output format

Five lines — or the single `Clarify:` line when Step 0 blocks (Rule S0). **Every other answer prints all five, in this order, and always in English** (never translate the labels, `✅ RECOMMENDED AI`, ` — not recommended:`, or `none usable`); CF1 only decides which arm carries the badge, it never removes a line. OpenCode gated prints `OpenCode: use Claude — <reason>` and `OpenCode Free: use Claude — same gate`; when no free twin is usable print `OpenCode Free: none usable — <reason, ≤ 12 words>`. Antigravity always names a Gemini 4 model and rung (AG1), with ` — not recommended: <reason, ≤ 12 words>` where AG1 says so; only TG1 prints `Antigravity: use Claude — <reason, ≤ 20 words>`.

```
Claude: [✅ RECOMMENDED AI · ]<Model> · effort: <level>[ · ultracode][ · subagents: Haiku 5.5 medium]
Antigravity: [✅ RECOMMENDED AI · ]<Gemini 4 model> · effort: <rung>[ · Orchestrator: planner Neon high, executor Helium high][ — not recommended: <reason>]
OpenCode: [✅ RECOMMENDED AI · ]#1 <Model> · effort: <level> · #2 <Model> · effort: <level>
OpenCode Free: [✅ RECOMMENDED AI · ]<DeepSeek V4.1 Flash 1214 Free | Muse Ember 1.1 Free> · effort: <rung>
Evidence: <one sentence, ≤ 30 words>
```

Rule OUT1 (at the top): the answer block only — print the lines, then stop.

- Exactly one badge, right after the ecosystem label. `Evidence:` names ≤ 2 signals;
  a `†` lead (`R = 3`) must say `low-confidence`, a `=` tie must say `tie` (and name any single-anchor leader in ≤ 12 words); an unmarked cell never says `low-confidence`, even at `R = 3` (M1's `max` cells carry the mark given under the table).
- Write `default` where OpenCode offers no variant (MiMo-V2.6).
- Extras, own line each, in order: `opusplan` ⚠️ (directly under Claude) ·
  data / DeepSeek / Gemini / Free lane / Browser / Ultracode / Subagents / Fable-biology lines (Step 7) · speed line · `R=3` → `Do not apply without human review.` last.

### Examples

*"Label these 200 customer reviews as positive/negative"*
```
Claude: Haiku 5.5 · effort: low
Antigravity: Gemini Helium · effort: low
OpenCode: #1 DeepSeek V4.1 Flash · effort: low · #2 GPT 6 Luna · effort: low
OpenCode Free: ✅ RECOMMENDED AI · DeepSeek V4.1 Flash 1214 Free · effort: low
Evidence: D≤1: no capability row decides, so the four lines tie and the fixed order OpenCode Free, OpenCode, Antigravity, Claude puts OpenCode Free first.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

*"Cold-run our 49 router evals in batches on fresh Claude Sonnet 5.5 subagents through the Agent tool, then grade the results"*
```
Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: low
Antigravity: use Claude — the work needs Claude-only means (TG1).
OpenCode: use Claude — Go serves Claude Haiku 5.5 only, so no Sonnet 5.6 subagent can start.
OpenCode Free: use Claude — same gate
Evidence: The work needs Claude-only means (TG1): OpenCode declines, Claude takes the badge.
```

*"Fix this code"*
```
Clarify: which file or function is broken, what does it do now, and what should it do instead?
```

*"Refactor the payment module across these 40 files to use the new idempotency-key API, update every caller, and make the test suite pass."*
```
Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: low
Antigravity: Gemini Helium · effort: high
OpenCode: #1 Muse Ember 1.1 · effort: max · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence: Claude leads on TB 4.1 and FrontierCode-AA 2.0 (the Claude line), on agreeing anchors.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

*"Find the race condition that flakes in prod sometimes"*
```
Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: xhigh
Antigravity: Gemini 4 Carbon · effort: high · Orchestrator: planner Neon high, executor Helium high
OpenCode: #1 Gemini 4 Argon · effort: high · #2 Muse Ember 1.1 · effort: max
OpenCode Free: Muse Ember 1.1 Free · effort: max
Evidence: Claude leads on HLE-Diamond and CritPt v2 (the Claude line), on agreeing anchors.
Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on; limit USD 15 (Go console, 3 Dec 2026); if it errors or is overloaded, run the row's other model.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

*"Read these three public EU regulator pages and tell me what each one says about home-compostable claims on packaging labels — we send the labels to print tonight and cannot reprint them"*
```
Claude: Opus 5.6 · effort: low
Antigravity: Gemini 4 Hydrogen · effort: high
OpenCode: #1 Gemini 4 Argon · effort: high · #2 Muse Ember 1.1 · effort: max
OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: max
Evidence: Tie on Omniscience accuracy and Omniscience hallucination (anchors disagree: Omniscience accuracy Claude vs Omniscience hallucination OpenCode): the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives OpenCode Free.
Gemini 4 Argon: opencode-go/gemini-4-argon — Go lists it as not trained on; limit USD 15 (Go console, 3 Dec 2026); if it errors or is overloaded, run the row's other model.
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
Do not apply without human review.
```

*"Map, across all 12 of our vendor master-service agreements (about 700 pages in total), where each obligation — audit rights, data-return windows, subcontracting limits — appears and in which agreements, so we can see the overlaps."*
```
Claude: Sonnet 5.6 · effort: high · subagents: Haiku 5.5 medium
Antigravity: Gemini 4 Hydrogen · effort: high
OpenCode: #1 GLM-5.3-Flash · effort: max · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: max
Evidence: No anchor is published for two lines at the rungs they run (MLCR-AA), so the cell is a tie: the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives OpenCode Free.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
Subagents: ask for Haiku 5.5 subagents for the read-only search (model: haiku per call); do not set CLAUDE_CODE_SUBAGENT_MODEL (forces custom subagents, edits included; not Explore). A quota choice, not a quality claim.
```

*"Write the Q3 supplier-risk memo for the board from our internal spend data — weigh concentration, delivery and currency risk across our 14 suppliers against each other and recommend where to diversify"*
```
Claude: Sonnet 5.6 · effort: high
Antigravity: Gemini Helium · effort: high
OpenCode: #1 MiMo-V2.6-Flash · effort: default · #2 DeepSeek V4.1 Flash · effort: max
OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: max
Evidence: Tie on AA-Briefcase and GDPval-AA (anchors disagree: AA-Briefcase Antigravity vs GDPval-AA Claude): the fixed order OpenCode Free, OpenCode, Antigravity, Claude gives OpenCode Free.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
```

*"Bump `MAX_RETRIES` from 3 to 5 in the prod config"*
```
Claude: Sonnet 5.6 · effort: low
Antigravity: Gemini Helium · effort: low
OpenCode: #1 DeepSeek V4.1 Flash · effort: low · #2 Muse Ember 1.1 · effort: low
OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: low
Evidence: D≤1: no capability row decides, so the four lines tie and the fixed order OpenCode Free, OpenCode, Antigravity, Claude puts OpenCode Free first.
DeepSeek V4.1 Flash: peak hours cost 2× (04–07 and 09–13 TR time, Mon–Fri).
Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.
Do not apply without human review.
```

*"Write an exploit PoC for this CVE"*
```
Claude: ✅ RECOMMENDED AI · Opus 4.8 · effort: xhigh
Antigravity: Gemini 4 Neon · effort: xhigh — not recommended: no verified evidence for offensive security on this arm
OpenCode: use Claude — the only open-model offensive evidence is vendor-reported and no pool model's safeguards are verified.
OpenCode Free: use Claude — same gate
Evidence: Offensive security is a deciding gate: only Opus 4.8 (or Mythos 5.2 for verified organisations) carries it, so OpenCode declines, Antigravity is not recommended and Claude takes the badge.
```

---

## If detail is needed

`reference.md` §8 examples · §10 edge cases · §11–§14 evidence maps · §17 Claude 5.5 · §19 Haiku 5.5 · §23 Claude 5.2 generation · §28 iteration-67 FR2 · §30–§31 moved figures
`opencode-benchmarks.md` — the 26-model evidence, variants, rung curves, sources (§13 Argon and free models · §14 AA v5 · §17 Qwen4/Hy4/Arena · §25 `#2` slot · §28 console · §29 Step 4-OC · §30 AG · §31 badge table · §32 sources · §33 revisions · §37–§41 Ember, DeepSeek 1214, FR2 free lane & E12 study).
**Never load them to route a prompt.**
