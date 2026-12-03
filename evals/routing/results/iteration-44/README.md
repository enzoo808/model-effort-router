# iteration-44 cold run (3 Dec 2026)

Cold run of the 24 evals whose entry changed in iteration-44 (VR1 value-ratio selection replacing BUD1, GLM-5.3 routable, Hy4 in the factual-recall
gate, `science` in GM1, Argon USD 15 / 23×, FR1 free-twin lines) plus the new eval `sc2`. Graded by `evals/routing/grade_routing.py` (regex, no LLM).
Branch `iteration-44`; the router files under test are those of commit `fa3bf85` (`skill/` is unchanged by the later `sc2` commit `97f4966`).
Goldens were never shown to any agent. No rule, golden or `skill/SKILL.md` text was edited to make a run pass.

**English: 21/24 on the first write; the three misses (`c1`, `c2`, `tg6`) were re-run once each in new fresh agents and all three missed again → 21/24
effective.** `sc2` passes on the first write (`Opus 5.5 · xhigh` with the Claude badge, `#1 Gemini 4 Argon · high`, `#2 Hy4 · high`, the
`Data:` line, the Gemini spend line, the speed line).

**Turkish mirror (9 ids): 4/9 raw; 6/9 with the declared `/fast` line appended to grading copies (`d1`, `w2`); after one re-run of each other miss, 8/9
with the declared `/fast` lines (raw 5/9). Open: `c2`.**

**Does a miss point to a rule gap?** Possibly two, both left unedited (details below): (1) `c1` — rule **PO1** ("the more cap-efficient of the two rows' `#1`s
goes first") has no answer once VR1's `share_eff = max(share, 0.40)` floors both candidates to 0.40; (2) `c2` second slot — **D3DIAG** says an adversarial
`D = 3` diagnosis carries `deep-reasoning` "with `agentic-code` or `terminal-tool`", without saying which, and under VR1 the two rows' `#1` differ
(`DeepSeek` vs `GLM-5.3-Flash`). The `c2` golden itself is a class-B error. No new finding touches VR1, the Hy4 recall gate, GM1 `science`, rule 11 or FR1.

## Method (as iteration-42)

- **Ids run (English, 24):** the 23 evals whose entry differs between `main` and `iteration-44` (computed by a script outside the repo) —
  `b1 b2 c1 c2 c3 o2 o3 d1 f1 m1 n1 p1 r1 u1 kw1 v1 x1 z1 w2 w3 ter1 al1 tg6` — plus `sc2`. Batches (6 ids each): 1 `b1 b2 c1 c2 c3 o2` · 2 `o3 d1 f1 m1 n1 p1` ·
  3 `r1 u1 sc2 kw1 v1 x1` · 4 `z1 w2 w3 ter1 al1 tg6`. **Turkish (9):** the ids of that list that have a Turkish counterpart in the iteration-42 mirror set —
  1 `c2 c3 d1 p1 v1` · 2 `z1 w2 w3 tg6`. `sc2` is new and has no Turkish counterpart.
- **Agents:** 6 first-pass fresh Sonnet 5.5 agents (Agent tool, `model: sonnet`; 4 English, 2 Turkish) and 6 single-eval re-run agents (`c1 c2 tg6` in English,
  `c2 v1 tg6` in Turkish). Every result file starts with `MODEL: claude-sonnet-5-5`.
- **Isolation:** one scratch directory per agent under `%TEMP%\it44` (outside the repo and OneDrive) holding only the 4-file install set copied byte-for-byte from the
  branch's `skill/` (checked with `cmp`) and `batch.txt` (ids and prompts from `evals.json`); Turkish: only `instructions.tr.md` and `batch.txt`. Re-runs used new
  folders with no first-pass output. Agents were told to read nothing else, never use the Skill tool, write each file once and never rewrite it, and report only
  `done N files`. The delivered first-write files are the ones graded.
- **`/fast` grading copies:** `tr-router/fast-copies/` holds the raw files plus, for `d1` and `w2` (the only raw misses were the missing line), the declared
  `⚡ Claude /fast available (...)` line; `tr-router/rerun-fast-copy/` does the same for the `v1` re-run. Raw files are untouched.
- **Grader selftest before the run:** 56/56 (with `sc2`).

## Scores

| | first write | after the single re-run | with declared `/fast` lines |
|---|---|---|---|
| English (24) | 21/24 | **21/24** (`c1`, `c2`, `tg6` missed again) | n/a |
| Turkish (9) | 4/9 | 5/9 (`tg6` passed) | first write 6/9 · **after re-run 8/9** (open: `c2`) |

English passes on the first write: `b1 b2 c3 o2 o3 d1 f1 m1 n1 p1 r1 u1 sc2 kw1 v1 x1 z1 w2 w3 ter1 al1`. Turkish raw passes: `c3 p1 z1 w3`; first-write misses `c2 v1 tg6`
and the declared `/fast` omissions `d1 w2`.

## Every miss

| id | run 1 | run 2 | class | action |
|---|---|---|---|---|
| `c1` (EN) | `#1 GLM-5.3-Flash · #2 DeepSeek V4.1 Flash` (golden: `DeepSeek · GLM-5.3-Flash`); Evidence names `terminal-tool` only | same pair | **A**, with a **possible rule gap (PO1)** | open; rule not edited |
| `c2` (EN) | `#1 Hy4 · #2 GLM-5.3-Flash` (golden: `DeepSeek · GLM-5.3`) | `Sonnet 5.5 · high · ultracode`, OpenCode badge: the agent scored the diagnosis `D = 2` `terminal-tool` and missed the adversarial `D = 3` | run 1 **B** (golden), run 2 **N** | golden for the maintainer |
| `c2` (TR) | `#1 Hy4 · #2 GLM-5.3-Flash` | same pair | **B** | same |
| `tg6` (EN) | `Sonnet 5.5 · medium`, OpenCode `low` (golden `high`; the agent read the 14-file feature as `D = 1`) | `medium` again | **A** | none |
| `tg6` (TR) | `medium` | `high`, passes | **A** (intermittent `D = 1` / `2` reading) | none |
| `v1` (TR) | `#1 GLM-5.3-Flash · #2 GLM-5.3`, OpenCode badge (the agent tagged `terminal-tool` alone and skipped the order/timing limb) | `Hy4 · GLM-5.3-Flash`, Claude badge: passes except the missing `/fast` line (declared; the grading copy passes) | **N**, borderline A as in iteration 42 | none |
| `d1`, `w2` (TR) | only the `/fast` line missing | not re-run | declared omission | none |

### `c1` — class A, possible PO1 gap

Prompt: Terraform a staging environment, deploy 12 services, seed data, run the smoke suite, fix what does not come up (three O1 phases, `ultracode`, MECH1). The
Claude line is correct both times. The golden pair `DeepSeek · GLM-5.3-Flash` is what two dominant tags (`agentic-code` + `terminal-tool`) give under PO1 when both
cells fall to efficiency and the more cap-efficient `#1` goes first. Both agents printed the `terminal-tool` left-column pair instead (`GLM-5.3-Flash · DeepSeek`), the first
naming `terminal-tool` alone. That is a tag reading (A): the prompt is Terraform / deploy / run-the-suite work that fits `terminal-tool` as well as `agentic-code`.
There is also a rule question: DeepSeek's share is 100 ÷ 588 = 0.17%, GLM-5.3-Flash's 100 ÷ 273 = 0.37%, and under VR1 both become `share_eff` 0.40, so "more cap-efficient"
is a tie when PO1 is applied literally. The golden's order is reproducible only from the raw shares. The maintainer decides: the tag reading (prompt) or the tie-break (PO1 / VR1).

### `c2` — class B (golden), plus a rule question on the second slot

The golden `DeepSeek V4.1 Flash · GLM-5.3` is the `agentic-code` right-column pair; it has no `Hy4`. The `c2` `tests_rule` text (not updated by the re-derivation) and PO1 say the
`deep-reasoning` row decided the badge, so `#1` is that row's `#1`, `Hy4` — which is what the `d1` and `v1` goldens do. Three of four runs printed `Hy4 · GLM-5.3-Flash` (the `d1` pair: second tag
`terminal-tool`); with `agentic-code` as the second tag PO1 would give `Hy4 · DeepSeek V4.1 Flash`. D3DIAG names both ("`agentic-code` or `terminal-tool` when it bisects or runs the system")
without choosing, so the second slot is ambiguous (A / possible gap); the first slot is not (B). The English re-run's `D = 2` reading is noise (N): it lost the Claude line, which passed the first time.

## Focus table

| id | iteration-42 | iteration-44 | note |
|---|---|---|---|
| `sc2` (new) | n/a | **EN pass** | Argon `#1`, Hy4 `#2`, `Data:` line, spend line, speed line, Claude badge — the GM1 `science` entry works |
| `v1` | EN pass after re-run | **EN pass · TR first write fail, re-run pass** | golden now `Hy4 · GLM-5.3-Flash`, Claude badge |
| `d1 w2 w3 z1 p1 c3` | pass | pass (TR: `/fast` line declared for `d1`, `w2`) | VR1 pairs, free-twin and Argon lines read correctly |
| `tg6` | EN first write `medium`, re-run `high` | EN `medium` ×2, TR `medium` then `high` | same `D = 1` / `2` reading; not tied to this iteration's change |
| `c1`, `c2` | pass | **fail** | golden pair vs. PO1 / D3DIAG, see above |

## Not run

- The **32 unchanged English evals** (31 plus `i1`, the cyber safeguard, skipped by instruction): `a1 s0a a2 a3 a4 a5 s0b e1 g1 h1 i1 j1 k1 k2 l1 o1 q1 t1 sc1 dr1 da1 dg1 y1 w1 w4 fa1 ar1 tg1 tg2 tg3 tg4 tg5`.
- The 17 Turkish counterparts that did not change, `sc2` in Turkish, and the trigger eval.

## Repo checks (iteration-44, before this commit)

All six CI commands green: `grade_routing.py --selftest` 56/56 · `check_policy_sync.py` · `check_opencode_pool.py` · `check_examples.py` · `check_readme_facts.py` (56 evals) · `check_mirror_rules.py`.

## Files

`eval-<id>.txt` English first pass (24) · `grading.json` (21/24) · `rerun/` the `c1 c2 tg6` re-runs with `grading.json` · `tr-router/` Turkish raw outputs (9) and `grading.json` (4/9) ·
`tr-router/fast-copies/` grading copies and `grading.json` (6/9) · `tr-router/rerun/` the `c2 v1 tg6` re-runs with `grading.json` · `tr-router/rerun-fast-copy/` the `v1` re-run with the declared line.

## Fix round (3 Dec 2026, commit `2f0a1ba`)

**What changed** (nothing else): (1) **PO1** gains "Cap-efficient means the higher raw `tasks/mo`, never the floored `share_eff`" (SKILL.md, `routing_policy.json`, the Turkish mirror). (2) **VR1** gains
"(equal `share_eff`: the higher E stays first)" in the same three places. This is *not* the clause first specified ("lower raw share precedes"): `derive_opencode_rows.py` breaks an equal-`share_eff` tie
with `min(..., key=share_eff)`, which keeps the first element, the higher E, so the script does **not** already prefer the lower raw share. Applying that key to a scratch copy moved seven left-column pairs in
each of the three cases (confidential, `--nc1`, `--image`), e.g. `terminal-tool` `GLM-5.3-Flash · DeepSeek` → `DeepSeek · GLM-5.3-Flash`, against the instruction not to move derived pairs; the
clause therefore states the behaviour the script has. The script and every derived pair are unchanged. (3) **Bytes:** SKILL.md 78,991 → 78,880 (limit 79,000); the two clauses cost 124, the cut freed 235 — the
"Why: ultracode already splits every task…" sentence after the O1 example blockquote (outside every rule block, no golden quotes it). (4) **`c2` golden** now `#1 Hy4 · high · #2 GLM-5.3-Flash · max`; Evidence figures use Hy4's HLE-Diamond 32.7 /
CritPt v2 39.0 (the SKILL.md race-condition example already prints them); `tests_rule` rewritten. (5) **`tg6` prompt** gains persistence across reloads, OS-setting default and three styling approaches
(plain CSS, CSS modules, inline styles) → one set of variables; golden unchanged. The Turkish runs use the same English `evals.json` prompts with `instructions.tr.md` as the router, so there is no separate Turkish prompt to edit.
Six checks 6/6 before and after.

**Method:** as above — 12 fresh Sonnet 5.5 agents (`model: sonnet`), one scratch folder each under `%TEMP%\it44fix` with the 4-file install set copied from `skill/` (`cmp`-checked; Turkish: only
`instructions.tr.md`) and `batch.txt`; goldens never shown; no Skill tool; one write per file; every file starts `MODEL: claude-sonnet-5-5`. Per-agent folders with `grading.json` are under `fix-round/` (`en-c1-a/b/c`,
`en-tg6-a/b/c`, `en-c2-a/b`, `en-d1v1`, `en-b1f1`, `tr-c2` with `fast-copy/`, `tr-tg6`).

| eval | runs (first write) | passes | notes |
|---|---|---|---|
| `c1` EN | 3 | **0** | all three: `GLM-5.3-Flash · DeepSeek` (golden `DeepSeek · GLM-5.3-Flash`) |
| `tg6` EN | 3 | **3** | Sonnet 5.5 `high`, OpenCode `DeepSeek · GLM-5.3-Flash` |
| `c2` EN | 2 | **0** | Claude line and `#1 Hy4 · high` correct; `#2 DeepSeek V4.1 Flash` (golden `GLM-5.3-Flash`) |
| `d1`, `v1` EN | 1 | **2** | the PO1/VR1 clauses did not move them |
| `b1`, `f1` EN | 1 | **2** | agentic-code pairs unchanged |
| `tg6` TR | 1 | **1** | `high`, as golden |
| `c2` TR | 1 | **1 with declared `/fast`** (raw: only that line missing) | `Hy4 · GLM-5.3-Flash` |

**Misses.**
- `c1` ×3 — **A** (tag reading), with no evidence about the new PO1 clause: the agents scored `terminal-tool` alone, so the left-column pair `GLM-5.3-Flash · DeepSeek` is the correct answer *for that reading*. With the
  first-round runs that is five of five runs reading `terminal-tool` alone; the prompt (Terraform, deploy, seed, run the suite, fix what does not come up) does not force `agentic-code`. The clause is therefore not shown to work or to fail; the
  maintainer decides between a sharper prompt and a `terminal-tool`-only golden.
- `c2` EN ×2 — **A, pointing to a rule gap (D3DIAG second slot).** Both agents took `deep-reasoning` + `agentic-code` ("bisect the commits") and printed `Hy4 · DeepSeek V4.1 Flash`, which is what PO1 gives for that tag
  pair; the Turkish agent took `terminal-tool` and printed the golden. D3DIAG says "`agentic-code` or `terminal-tool` when it bisects or runs the system" without saying which. The first slot is now stable (5 of 5 runs on `Hy4`). Not edited.

**Not run:** `c1` in Turkish (no Turkish counterpart in the nine-id mirror set); the other 50 evals; the trigger eval. Nothing was changed to make a run pass.

## Fix round 2 (3 Dec 2026, commit `5093f92`)

**Decisions applied:** VR1 equal-`share_eff` clause accepted as written; **`c1` golden** (class B) is now the terminal-tool left-column pair `#1 GLM-5.3-Flash · max · #2 DeepSeek V4.1 Flash · max` (Claude line, MECH1,
Ultracode and DeepSeek lines unchanged; Evidence and `tests_rule` now name the terminal-tool row; prompt untouched); **D3DIAG** (class C) now chooses: `terminal-tool` when the diagnosis bisects, reproduces or runs the system without
changing code, `agentic-code` only when it also edits code across files (SKILL.md, `routing_policy.json`, `instructions.tr.md` together). SKILL.md 78,880 → 78,965 bytes, no cut needed. The `d1`, `v1`, `c2` and `dg1` goldens
already follow the wording (race condition, reproduce-and-fix, bisect-and-revert are terminal-tool; `dg1` is tool-less analysis). Six checks 6/6, self-test 56/56. Same method as fix round 1 (`fix-round-2/`, scratch `%TEMP%\it44fix2`).

| eval | runs (first write) | passes |
|---|---|---|
| `c1` EN | 3 | **3** |
| `c2` EN | 3 | **3** |
| `c2` TR | 1 | **1 with the declared `/fast` line** (raw: only that line missing) |
| `d1`, `v1` EN | 1 | **2** |
| `dg1` EN | 1 | **1** |

**Misses:** none beyond the declared Turkish `/fast` omission (class: declared). Nothing was changed to make a run pass. **Not run:** the other evals, `tg6`, `b1`, `f1`, the trigger eval.

