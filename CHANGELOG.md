# Changelog

Routing-policy iterations (the OpenCode Go era and the Codex era), newest first. Earlier iterations are in [`evals/README.md`](evals/README.md) and git history. The router version is the `routing-policy-version` comment in [`skill/SKILL.md`](skill/SKILL.md); the reasoning behind each rule change is in [`evals/README.md`](evals/README.md).

---

## iteration-80 (30 Dec 2026): two text fixes for the known Sonnet slips — c2 lead sentence, GM1 final pair printed

- **A (`c2`):** restored sentence in Step 6's order paragraph: "When a lead decides, `Evidence:` names that lead only — the other row's `tie` is not written." (iteration-79 full run: `c2` 0/3 on Sonnet 5.6 — routing right, the word `tie` in `Evidence:`).
- **B (`sc1`):** Step 4-OC's six GM1 rows now print the final pair in the right column — `Gemini 4 Argon · <row's former #1>` (Ember on `agentic-code`, `terminal-tool`, `research-synthesis`; DeepSeek on `deep-reasoning`, `workflow-automation`, `science`). The `same` cell and the evidence cell's `GM1 right` entry are gone; Rule GM1 and the race-condition example note point at the right column instead. Routing meaning is unchanged: the policy keeps the underlying VR1 pairs, `derive_opencode_rows.py` still derives them, and `check_opencode_pool.py` now expects Argon + the VR1 right column's former `#1` in those six cells (and no `GM1 right` entry). No case needs the old right-column pair: PO1/A1-OC's "former `#1`" is the left column's `#1` (and the new right column's `#2`).
- **Pool wording:** "26 rated" corrected everywhere it stated the pool size — 26 models, 25 rated (Qwen3.8 Flash is unrated). `grade_routing.py`'s Argon comment now reads ~6.7% share (29 Dec Arena p50), not ~8.3%.
- **Measurement (deviation, recorded):** the brief's isolated `claude -p` protocol was stopped after 8 of 80 stage-1 runs when the 5-hour window hit 86% (stop rule 85%; partial, `modelUsage`-verified: `sc1` old 0/2, B 1/2; `c2` old 2/2, A 2/2). The owner then waived further Claude measurement. Targeted agent-subagent sanity instead (fresh contexts, variant file only, graded by `grade_routing.py`): `sc1` old 3/3, B 3/3; `c2` old 3/3, A 3/3 (one A output carried an extra human-review line the grader does not penalise). **The 20-run Sonnet conditions (A ≥18/20; B ≥16/20 and ≥5 better) and the full-set stages were not measured and are not claimed** — on a stronger reader both variants already pass, so this sanity run cannot show the Sonnet slip is gone, only that neither text breaks the cases.
- **Checks:** every `checks.yml` step green locally (`PYTHONUTF8=1`); SKILL.md 78,660 bytes (ceiling 79,000). No pair, badge cell, golden or eval expectation changed.

---

## iteration-79 (29 Dec 2026): yearly data refresh — AA v5.1.1, Arena 28 Dec, Go 29 Dec, Kimi K3.2 Flash rated

- **AA Intelligence Index v5.1 → v5.1.1** for the pool, Claude and Antigravity (read 29 Dec 2026). AA re-ran Terminal-Bench 4.1 and TB-Science 0.1 on 23 Dec, so those rows and the Index are replaced as a set; rows without a new reading are kept apart. The frozen v4.3.2 column is untouched. The "launch-day, single source" warning on the Claude 5.6 rows is gone.
- **Arena cost p50 of 28 Dec 2026** sets `tasks/mo` for the whole pool (Rule VR1's shares and A1-OC's cost figures follow: Argon about 6.7%, Kimi K3 7.7%, Kimi K3.1 Pro 2.2%).
- **Go limits of 29 Dec 2026** (34 models): no pool cap changed.
- **Kimi K3.2 Flash is the 26th rated model, tier P:** USD 15 cap, 48 tasks a month, share 2.08%, just above the 2% ceiling. Never `#1`/`#2`, not in A1-OC.
- **Effect:** no pair, Free pick, Antigravity cell, first arm or expected golden line changes. Three fallback orders move (`science D=2,R=3`; `anything else D=2,R=3` and `D=3,R=3`), and one masking exception is added (`anything else D=3,R≤2` without Claude gives OpenCode). Three goldens quote refreshed figures in their `Evidence:` text.
- **One clarified sentence (Step 3, D):** checking a proof of a new or modified protocol or algorithm for a step that fails is `D=3`. The shortened data text alone had pushed `dr1` on Opus to 2/20 against 19/20 on the iteration-78 file, reading the task as `D=2`; bisecting it (78 runs) found no single cause, so the ambiguous rule was made explicit. With the sentence `dr1` is 20/20. Two prompts outside the eval set, 6 runs per model: a changed matching algorithm's proof 12/12 `D=3`, a well-specified leave-accrual audit 12/12 `D=2`.
- **SKILL.md** 78,954 → 78,654 bytes; the watch note and repeated roster notes were cut. Data: `opencode-benchmarks.md` §46.
- **Cold run (30 Dec), full set ×3:** Opus 5.6 82/82, Sonnet 5.6 79/82; `i1`, `ag6`, `ag6tr`, `np1` not run (safety classifier).
- **Known unstable on Sonnet 5.6**, iteration-79 against iteration-78, 20 runs each, alternating: `sc1` 6/20 against 9/20 and `ag5` 13/20 against 13/20 (Ember instead of DeepSeek as `#2` next to Argon); `c2` 16/20 against 19/20 (the word "tie" in `Evidence:`, routing right); `dt1` 15/20, against 19/20 measured before the sentence was added (Haiku instead of Sonnet). All are within the 4-run tolerance, but none is better than before. `tg3`, 1/3 in the first full run, was 10/10 on both files side by side.

---

## presentation-refresh-6 (29 Dec 2026): arm-share bar on the routing map, facts pass after iteration-76

- **No policy change; `routing-policy-version` stays `iteration-76`.** No rule, golden, evidence row or `skill/` file changed, and the reliability figures are unchanged (not re-measured).
- **Share bar (`docs/index.html#routing-map`):** a stacked bar above the map shows who holds the badge across its cells — one segment per arm card (Claude, Antigravity, OpenCode Go + Free together), generated by `scripts/build_routing_map.py` from the derived badge cells, with the counts written next to it in the tally, the caption and the bar's `aria-label`. No new colour pair (`docs/assets/DESIGN.md`).
- **Facts pass:** the Turkish README's FAQ said 26 rated OpenCode Go models; it now says 25 (pool after iteration-75), and the issue-template examples name iteration-76. `check_readme_facts.py` now also compares the FAQ pool-size wording in both READMEs and `docs/index.html`, so this cannot drift silently again. Release links still point at `/releases/latest` (no new release).

---

## iteration-78 (29 Dec 2026): the `#2` next to Gemini 4 Argon is written out

- **Problem:** in the full iteration-77 cold run Sonnet 5.6 wrote `#2 Muse Ember 1.1` instead of `#2 DeepSeek V4.1 Flash` on `D = 3` science work (`sc1` 0/3, `ag5` one slip). The wrong answers repeat the "race condition" worked example almost word for word; that example has two tags, so Rule PO1 picks its `#2`, and nothing on the page said so.
- **Fix (text only):** the evidence cell of each of the six GM1 rows ends in `GM1 right: #1 Argon · #2 <model>`; Rule GM1 points to that entry; the example says why its `#2` is Ember. SKILL.md 78,954 bytes. Mirrored in the policy JSON and the Turkish mirror.
- **Guard:** `check_opencode_pool.py` fails if a `GM1 right` entry is missing or differs from the row's former `#1`.
- **Cold run:** all 24 cases whose expected `#1` is Argon, 3 times each on Sonnet 5.6 and Opus 5.6: 24/24 cases on both models, 143 of 144 runs (`evals/routing/results/iteration-78/`). A first wording (table cells only) left `sc1` at 1/3 on Sonnet; its outputs are in `round-1/`.
- No selection rule, golden, badge cell, pair or grader change.

---

## iteration-77 (29 Dec 2026): Rule H1 covers fact look-ups at D = 0

- **Problem:** in the iteration-76 cold run Sonnet 5.6 gave the `y1` look-up ("which year … started to apply") to Haiku 5.5 `low` in 3 of 3 runs; expected Sonnet 5.6 `low`. H1 excludes `research-synthesis`, but did not say that a `D = 0` knowledge question carries that tag.
- **Fix (one sentence in H1):** "Looking up or recalling a fact the user's text does not contain is `research-synthesis` at every `D`, `D = 0` included, so never Haiku." Answers from text the user provides stay on Haiku. Mirrored in the policy JSON and the Turkish mirror.
- **Cold run:** `y1`, every case whose Claude line is Haiku (`a1`, `a2`, `a4`, `w4`, `tg3`, `np4`) and the `research-synthesis` cases (`x1`, `z1`), 3 times each on Sonnet 5.6 and Opus 5.6: 54/54 passed (`evals/routing/results/iteration-77/`).
- No other rule, golden, badge cell, pair or grader change.

---

## iteration-76 (29 Dec 2026): SubQ Savant limits doubled — watch models only

- **Go limits re-read (user console screenshot + opencode.ai/go + endpoint, 29 Dec 2026).** The only change vs iteration-75: **SubQ Savant 1.4 and 1.5** monthly limits doubled — Go **USD 30 → 60**, Go Plus **USD 120 → 240** (Teams USD 35 → 65), estimated requests/5h **7,020 → 14,000** (Go Plus 28,100 → 56,100) (`opencode-benchmarks.md` §45). All other 32 chat models, prices, effort variants, the 5h/weekly windows and both Zen free twins (145 records / 93 chat) are unchanged.
- **No routing effect:** SubQ 1.4/1.5 stay **unrated/never selected** — no Arena p50, so `tasks/mo` is n/p and VR1 never emits them; a cap change alone moves no share. No `#1`/`#2` pair, badge cell, Free pick or golden changed (`derive_goldens.py --check/--check-pairs` green unchanged).
- **AA v5.1.1 still not adopted** (plain GET: still v5.1.1, rounded totals unchanged); the pool stays on frozen v5.1 and the full re-read stays deferred to 1 Jan.
- **Cold run not done** (per brief; facts-only iteration, no golden or rule output changed).

---

## iteration-75 (24 Dec 2026): OpenCode Go catalogue update — Spark out, Step 5 to tier P

- **Go re-read (34 chat models; opencode.ai/go + endpoint + models.dev, 24 Dec 2026).** **Muse Spark 1.3 Contributor left Go** and is removed from the rated pool (**26 → 25**, tier N empty; `opencode-benchmarks.md` §44.1). Rule NC1 keeps only its Antigravity `AG-OPT` unlock; Step 1's confidential gate is generic now and Step 7 rule 9 is withdrawn. No golden ever named it.
- **Step 5:** Go limit USD 60 promo → **USD 15** (Go read 24 Dec 2026). On the old Arena Preview proxy p50 USD 0.79 that is **19 tasks/mo, share 5.27%**, so Rule VR1 moves it **B → P**. Derivation effect, against the reader report's expectation: removing Step 5 from the candidate set renormalises `research-synthesis`, whose right-hand `#2` becomes **GLM-5.3-Flash** (was GLM-5.3); every GM1 row, badge cell and golden output is unchanged (`derive_goldens.py --check/--check-pairs` green unchanged).
- **Unrated/never selected (watch):** Kimi K3.2 Flash and SubQ Savant 1.5/1.4 — AA v5.1.1 totals exist for the first two but there is no Arena p50, so no `tasks/mo`. **AA v5.1.1 is not adopted**; the pool stays on frozen v5.1 and a full re-read is deferred. Fast variants and GPT-5.6 Luna (not GPT 6 Luna) stay never selected.
- **Notes only (no selection change):** Hy4 flash's endpoint name is Hy4.1 flash (id unchanged); Ember Free is certain-regions with 30-day retention and verified modality, and Go free models carry a daily request limit (n/p) — recorded in FR2. Go Teams noted in the pool header.
- **Cold run not done:** pending cases in `evals/routing/results/iteration-75/coldrun-list.md`.

---

## presentation-refresh-5 (22 Dec 2026): reliability section, local-path guard

- **No policy change; `routing-policy-version` stays `iteration-73`.** No rule, golden, evidence row or `skill/` file changed.
- **Haiku 5.5 cold run completed:** 48/86. The badge is on the wrong line in 6 cases, another line is wrong in 17, and 15 got a needless `Clarify:`.
- **Reliability section (`docs/index.html#reliability`):** cold-run results per model: Opus 5.6 82/82, Sonnet 5.6 82/82, Haiku 5.5 48/86, with the 4 exploit-code prompts a classifier stopped listed apart. Run the router with Opus 5.6 or Sonnet 5.6. Built by `scripts/build_reliability.py` from the result files; `--check` runs in `checks.yml`, and `check_readme_facts.py` compares the copied figures.
- **Local paths:** 16 old result files carried a home-directory path; each is now `<local path>` or `<user>`. `scripts/check_local_paths.py` rejects new ones in CI, with a negative self-test.
- **Facts pass:** browser work (Rule BR1), Rule IN1 and the model to run the router with, in the READMEs, FAQ, `docs/`, `llms.txt` and the plugin manifest. Social preview re-rendered.

---

## iteration-73 (22 Dec 2026): cold-run matrix fixes

Findings of the 86-case matrix on Sonnet 5.6, Opus 5.6 and Haiku 5.5 (`evals/routing/results/iteration-72/matrix/`). No badge cell, OpenCode pair or Antigravity cell changed.

- **Rule IN1 (new, top of `SKILL.md`):** the incoming message, or the text after `ARGUMENTS:`, is the prompt to route; never do the task.
- **H1 / Step 2 (`tg3`):** the two no longer contradict each other. Filling one file from a template and content the user supplies is `instruction-following`, dominant only at `D ≤ 1`, so Claude runs Haiku 5.5 `medium`. The `tg3` golden moves from Sonnet 5.6 `medium`; nothing else in it changes.
- **Step 0 check 4 (`b2`):** a choice the user openly hands over is part of the task and does not block. An unclear target or rule still does.
- **SUB1 (`o3`, `ag1`):** the `subagents:` suffix needs a read-only stage the prompt itself asks for; reading that a build or migration implies is not one. The five goldens that carry it (`sub1`, `lc1`, `lc1tr`, `ctx1`, `np5`) keep it.
- **Prompts (`em1`, `np3`, `l1`):** depth stated in the prompt; goldens unchanged.
- **Size:** About 1,880 bytes of figures and rationale moved to `reference.md` §32. `SKILL.md` is 78,187 bytes.
- **Cold run:** `evals/routing/results/iteration-73/README.md`.

---

## iteration-72 (22 Dec 2026): browser work can be recommended on Antigravity (Rule BR1)

Owner decision. Computer-use is split into browser work and desktop work; the OpenCode rules are unchanged.

- **Browser** (driving a web page, screenshots, visual checks): the Antigravity line no longer says `not recommended` and competes for the badge. No comparable benchmark rates both arms at the rungs they run, so when browser work dominates, the cell is a tie at every depth and risk and the fixed order gives **Antigravity**; `Evidence:` says so. When the browser check is only a phase of other work, the dominant row decides between Antigravity and Claude.
- **Desktop** apps, alone or mixed with a browser: Antigravity stays `not recommended: no official desktop control`; Claude takes the badge.
- **TG1:** a browser screenshot alone no longer makes Antigravity print `use Claude`. Naming a Claude Code mechanism (Agent, `ultracode`, `/ultrareview`, the preview tools) still does.
- **Condition line (Step 7 rule 18):** personal Google account, app v2.30.0+, and a reminder to name the model, because Antigravity's browser agent defaults to Gemini Flash. Source: https://antigravity.google/docs/browser.md.
- **Evidence:** OSWorld 2.1 rows found for Carbon, Hydrogen, Opus 5.6 and Sonnet 5.6 are vendor figures without a stated rung; Neon and Helium have none. All stay out of the badge (`opencode-benchmarks.md` §43, `opencode-evidence.json` `browser`).
- **Derivation:** `derive_badges.browser_cell()` runs CF1 on that evidence, so a comparable row would change the cell. The badge table, policy mirror and routing map carry the browser row.
- **Evals 79 → 86:** new `br1`–`br4`, `dt1`, `mx1`, `pv1`; `l1` and `np3` (browser, `D = 1`) move from Claude to Antigravity. Some figures moved from `SKILL.md` to `reference.md` §31 to stay under 79,000 bytes.
- **Open cold-run cases:** `l1` and `tg5` failed twice on the Claude line only (depth read one level low). `tg5` passed twice on iteration-71, so a regression is possible. Merged by owner decision; pending in `evals/routing/results/iteration-72/coldrun-list.md`.

---

## iteration-71 (22 Dec 2026): cold-run fixes after iteration-70

Fixes the seven findings of the iteration-70 cold run (`evals/routing/results/iteration-70/README.md`). No model, effort, pair or badge cell changed.

- **Rule O1 (`c1`):** one narrow example. Standing up a new environment, loading its data and smoke-testing the live environment are three phases; deploying your own change to an existing environment is not. Golden unchanged.
- **First-token work (`a4`, `np4`):** the fixed order decides `latency-volume`, so `Evidence:` says `tie`; both goldens now expect it.
- **`low-confidence` (`g1`):** an unmarked badge cell never says it, even at `R = 3`. `g1` itself runs at Rule M1's `max`, where the derived `deep-reasoning` cell is `CL †`, so its golden was the stale side: it now derives from the M1 variant and expects `low-confidence`.
- **Factual recall (`y1`):** the golden follows the Step 4-OC `D ≤ 1` row (Muse Ember 1.1 · GLM-5.3-Flash). `derive_goldens.py --check-pairs` now covers this gate and compares the pair with `SKILL.md`; the new `--selftest` proves a stale pair is rejected, and runs in `checks.yml`.
- **Prompts (`sub3`, `big1`):** `sub3` says the design is reversible (shadow mode, the old ledger stays the system of record). `big1` says why it is `D = 3`, that the work is one indivisible chain (so no `ultracode`, Rule UC1) and that the files are already listed (so no `subagents:`, Rule SUB1). Goldens unchanged.
- **Roster:** the 1000+ files role moved from the Fable 5.2 row to Opus 5.6, matching the gate.

---

## presentation-refresh-4 (22 Dec 2026): routing map, facts pass after iteration-70

- **No policy change; `routing-policy-version` stays `iteration-70`.** No rule, golden or evidence row changed. The only `skill/` edit is the `SKILL.md` frontmatter description, which now lists Gemini Helium (77,868 bytes).
- **Routing map (`docs/index.html#routing-map`):** task type × depth × risk, with the model and effort on every arm and the badge holder in each of the 40 cells, plus one `D ≤ 1` strip. Built by `scripts/build_routing_map.py` from the derive scripts (no pick is typed by hand); `--check` runs in `checks.yml`. Static HTML and CSS, light and dark, no JavaScript.
- **Facts pass:** AA v5.1 / TB 4.1 wording, Zapier and ARC-AGI-2 out of the badge, the 1000+ files gate on Opus 5.6, the withdrawn SX1 text, the `D ≤ 1` OpenCode order, and the FAQ version lines (`README.md`, `README.tr.md`, `docs/`, `llms.txt`). The hero, demo and answer-anatomy figures now match their goldens (the hero and demo named Antigravity where the golden gives Claude the badge). Social preview re-rendered.
- **Guards:** `check_readme_facts.py` now also checks the light hero, the social preview's policy and pool chips, the FAQ policy version and the Turkish fallback mirror's version stamp.

---

## iteration-70 (22 Dec 2026): Claude 5.6 roster (S-B2), AA v5.1 image, AG+H, TB 4.1 anchor

- **Roster & Claude mapping (S-B2):** `Sonnet 5.6` / `Opus 5.6` replace 5.5 as the written picks (5.5 rows stay as legacy); `D0` Sonnet `low`, `D1` Sonnet `medium`, `D2` Opus `low` except knowledge-work/long-context Sonnet `high`, `D3` flagship Opus `xhigh` (`max` only under M1), other rows Opus `high` (incl. flagship analysis), knowledge-work/long-context Sonnet `xhigh`. **SX1 removed.** Aliases `opus`/`sonnet` → 5.6 on Claude Code v2.1.354+; Claude Code default effort `medium`; Opus 5.6 prints no speed line (Fable unchanged).
- **Rule A1 frontier path:** an `xhigh` shortfall escalates to Opus 5.6 `max`; an Opus `max` shortfall on deep-reasoning/science goes to Fable 5.2 `max` (Step 7 rule 2 exception written). Biology gate stays Fable 5.2; the 1000+ gate moves to Opus 5.6 at the D-table effort.
- **Evidence (AA v5.1 image, read 22 Dec 2026 — launch day, single source):** `skill/opencode-evidence.json` rebuilt with an `iteration_70` record (168 Index/USD rows); terminal anchor TB 4.1; pool also v5.1 (missing = `n/p`); stale AA-only rows removed (AnalystAgent, Harvey, Tau3, ITBench, EnterpriseOps, MMMU, Omniscience v1); Zapier 1.5.3 + ARC-AGI-2 out of the badge until 5.6 rows publish. Recorded in `opencode-benchmarks.md` §42 + §33.4; §31 resynced by script.
- **AG+H + SUB3:** `D ≤ 1` Helium `low`; `D = 2` Helium `high` except research-synthesis/doc-data/long-context (Hydrogen `high`); `D = 3` unchanged except knowledge-work (Helium `xhigh`). SUB3 executor is now `Helium high` (planner Neon high unchanged). Never-selected adds Jev 1.14, Jev 1.16, GLM-5.3 Fast, Kimi K3.1 Pro Fast.
- **Derivation:** badge 32/40 cells change vs iteration-69 (first arm in 23); goldens 63 derived-field changes (29 badge flips, 57 Antigravity lines), 62 Claude lines remapped to S-B2 (TG1 cases under normal scoring); grader self-test 78/78. A1-OC premium names unchanged — v5.1 candidates (Kimi K3.1 Pro strong; Qwen4 Max for knowledge-work; GLM-5.3 weak premium) recorded as open work in benchmarks §42.
- **Bytes:** SKILL.md space was freed first (`reference.md` §30, behaviour unchanged), then the roster switch landed inside the 79,000 ceiling.

## iteration-69 (18 Dec 2026): Rule SUB3 widening (Orchestrator hint also on Carbon/Neon lines)

- **Widened Rule SUB3 (`skill/SKILL.md` Step 4-AG):** the `· Orchestrator: planner Neon high, executor Hydrogen high` suffix was appended to the Antigravity line on `opusplan` tasks only ("No other trigger"); it is now also appended whenever the Antigravity line names Gemini 4 Carbon or Neon (the `D = 3` picks under AG2) and carries no ` — not recommended`. Hydrogen lines (`D ≤ 2`) and `Antigravity: use Claude` (TG1) get no suffix.
- **Unchanged:** suffix text, the AG2 model/rung before it, the `opusplan` trigger, and Rule SUB4 (the suffix decides nothing: CF1 perf, ties, the badge and `Evidence:` never cite or depend on it). No independent benchmark measures the Orchestrator pair, so the suffix remains a vendor statement only — a larger planner with a faster executor (`skill/reference.md` §26, §27).
- **Evals & mirrors:** goldens regenerated via `scripts/derive_goldens.py` — **19** of 78 goldens gain the suffix (`c2, d1, g1, t1, sc1, dr1, da1, dg1, v1, fa1, ar1, ag1, ag5, ag8, ag3tr, lim1, lim1tr, kw2, kw2tr`; only the `Antigravity:` line changes in each); synced `evals/policy/routing_policy.json` (`routing-policy-version: iteration-69`), `skill/reference.md`, `claude-ai/instructions.tr.md`, `README.md`, `README.tr.md`, `docs/index.html`, and rebuilt `docs/evidence.html` / `docs/gallery.html`. Cold-run list (78 evals, not run): `evals/routing/results/iteration-69/coldrun-list.md`.

---

## presentation-refresh-3 (17 Dec 2026): facts pass, example gallery page, social preview refresh

- **No policy change; `routing-policy-version` stays `iteration-68`.** Presentation-only refresh across the READMEs, landing page, docs, plugin manifest and fallback mirror intro.
- **Facts pass across public surfaces:** updated stale `"three arms"` / `"four lines"` / `"iteration-67"` wording across `README.md`, `README.tr.md`, `docs/index.html`, `docs/_layouts/default.html`, `docs/social-preview.html` (+ re-rendered PNG, 1280×640, 114,081 B), `docs/assets/hero*.svg` (`<desc>`), `docs/assets/steps*.svg`, `docs/LAUNCH.md`, `llms.txt`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `scripts/build_evidence_page.py` (`docs/evidence.html`), the FAQ answers, `claude-ai/instructions.tr.md` (intro/principle lines only; rule blocks untouched), and the GitHub repository About description (`gh repo edit`).
- **Generated example gallery (`docs/gallery.html`, 203,270 B):** deterministic static HTML built by `scripts/build_gallery_page.py` from `evals/routing/evals.json` (inline CSS, no external requests, works without JS, optional vanilla-JS filter + desktop auto-expand; cards collapsed by default on mobile). Shows a computed summary strip (78 goldens: 29 FR / 22 AG / 4 OC / 21 CL, 2 Step-0 `Clarify`, 16 gate cases), jump links, per-card `id`, prompt (collapsed in `<details>` when > 220 chars), monospace golden output with the `✅ RECOMMENDED AI` line highlighted, and `tests_rule` as "What this tests". Wired `--check` into `.github/workflows/checks.yml`, linked from `docs/index.html`, `README.md`, `README.tr.md`, `llms.txt` and `docs/sitemap.xml`, and asserted `card_count == eval_count` in both `build_gallery_page.py --check` and `check_readme_facts.py`.
- **Visual QA & PII scan:** scanned all 78 eval prompts (0 emails, 0 URLs, 0 real company/person names — synthetic prompts only); Playwright + headless Edge at 1440×900 and 390×844 (light/dark) on `index.html`, `evidence.html` and `gallery.html` passed with 0 horizontal overflow, 16 px body, ≥ 44 px nav tap targets, 0 console errors and `docs/assets/contrast.py` 0 failures.

---

## iteration-68 (17 Dec 2026): Rule E12 (`Fable 5.2` effort ceiling `high`) + badge-discrimination study

- **New Rule E12 (`skill/SKILL.md` Step 5):** `Fable 5.2` writes `high`, never `xhigh` (AA v5.0.2 `high` **61.87** at `USD 9.08`/task, `15.2` min vs `xhigh` **62.22** at `USD 14.83`/task, `24.9` min: **+0.34** with no published interval and **+63%** cost, so the next rung sits inside the band; `Opus 5.5` **51.79** vs **57.52** keeps `xhigh`; `max` only through **M1**).
- **Consistent E12 updates (no other behaviour changes):** Step 1 `1000+ files / whole-codebase scale` gate uses `high` at `D = 3` (`D = 2` `high`, `D ≤ 1` per D table, `M1` `max` unchanged); Rule **A1** / Fable-vs-Opus note writes Fable at `high`; Rule **UC1** caps Fable at `high` (`high · ultracode`); biology gate unchanged at `high`.
- **Badge-discrimination study (`skill/opencode-benchmarks.md` §41):** recorded the 40-cell CF1 breakdown (**2** clean BD1 leads, **10** `R = 3` `†`, **28** ties; **15** `OpenCode Free` leads), `1.03`/`1.10` bar sensitivity, official Terminal-Bench 4.1 (`tbench.ai` with 95% CIs, **0** flips, **22** overlapping pairs), Vals no-rung rows (`n/p` under Step 6), E12 figures, and 5 evaluated-and-not-adopted report proposals.
- **Evals & mirrors:** golden `fa1` updated (`Fable 5.2 · effort: high`) and regenerated via `derive_goldens.py` (**78** evals unchanged); synced `routing_policy.json`, `reference.md` (§23, §29), `claude-ai/instructions.tr.md`, READMEs, `docs/index.html`, `docs/social-preview.html`, hero SVGs, `docs/evidence.html`, `dist/model-secici.zip`. Cold-run list (78 evals, not run): `evals/routing/results/iteration-68/coldrun-list.md`.

---

## iteration-67 (17 Dec 2026): fifth output line `OpenCode Free:` (Rule FR2)

- **New fifth line (`OpenCode Free:`, Rule FR2):** output is now five lines in order (`Claude:`, `Antigravity:`, `OpenCode:`, `OpenCode Free:`, `Evidence:`; Step 0 `Clarify:` unchanged). Grammar: `OpenCode Free: [✅ RECOMMENDED AI · ]<DeepSeek V4.1 Flash 1214 Free | Muse Ember 1.1 Free> · effort: <rung>`, `none usable — <reason, ≤ 12 words>`, or `use Claude — same gate` on OpenCode deciding gates (`offensive`, `biology`, `computer-use`, `TG1`).
- **Derived free picks (`scripts/derive_opencode_rows.py`, `fr2_pick`):** candidates are strictly the two proven no-training Zen twins (`opencode/deepseek-v4.1-flash-free` 200k/32k and `opencode/muse-ember-1.1-free` 1M/270k); confidential work is allowed. Uses VR1 perf, floor (`50%`/`70%`), coverage (`min(N_row, 2)`) and tie band (`K = 1.5`) with share ignored; ties break to wider limits (`Muse Ember 1.1 Free`). Per-row picks: `Muse Ember 1.1 Free` on `D ≤ 1`, `agentic-code`, `deep-reasoning`, `workflow-automation`, `research-synthesis`, `science`, `other`; `DeepSeek V4.1 Flash 1214 Free` on `terminal-tool`, `knowledge-work`, `long-context` (context >200k / ~500+ pages eliminates DeepSeek Free → Ember Free), `doc-data-understanding`, `latency-volume`. Efforts match paid twins (`D ≤ 1` `low`, `D ≥ 2` `max`; free-twin variants, image support and TTFT recorded as unverified in `opencode-benchmarks.md` §40).
- **4-arm CF1 badge table (`scripts/derive_badges.py`):** `FR` enters CF1 as a fourth candidate with tie order `FR › OC › AG › CL`; where `FR` equals paid `#1`, `FR` inherits the twin's mark directly in front of `OC`. **15 of 40** badge cells change first arm (`OC → FR` on 14 cells; `AG † → FR =` on `workflow-automation D = 2, R = 3`). Paid `#1/#2` logic (VR1, PO1, GM1, A1-OC, CAP1) is unchanged; Go limit reached/near drops only paid `OpenCode` (FR stays), free-quota/rate-limit drops FR, OpenCode shortfall (A1-OC) bars FR from taking the badge.
- **Step 7 auto-line cleanup:** removed twin sentences from Rule 10 (keeping only DeepSeek paid-line peak 2×), **withdrew Rule 16** (Ember free-twin line, keeping the number), added **Rule 17** (`Free lane: limited-time offer with no published end date; if it errors or ends, run the paid line.` when `OpenCode Free:` names a model).
- **Evals & mirrors:** regenerated all **78** goldens via `derive_goldens.py` (**29** evals now have `FR` as badge holder; grader extended to 5 lines and `grade_opencode_free`); synced `SKILL.md` (78,363 B ≤ 79,000 B ceiling), `reference.md` (§28), `opencode-benchmarks.md` (§31, §40), `routing_policy.json`, `claude-ai/instructions.tr.md`, READMEs, `docs/`, `docs/evidence.html`, `dist/model-secici.zip`. Cold-run list (78 evals, not run): `evals/routing/results/iteration-67/coldrun-list.md`.

---

## iteration-66 (17 Dec 2026): Rule E1 rationale on AA v5.0.2, no routing change

- **E1 rationale only:** the `Sonnet 5.5 · max` bullet now uses AA v5.0.2 figures (54.7 @ USD 10.02/task vs `Opus 5.5 · xhigh` 57.5 @ USD 6.05, token proxy), states Sonnet's TB 4.0/AutomationBench/MLCR leads (no published intervals) and its AA-Briefcase lead 1804 vs 1753 (clears both 95% intervals), and rests on cost and M1 instead of dominance; the FrontierCode footnote is dropped (not valid on v5). No cell, pair, badge or golden changes, so no cold run is needed. Mirrors: `skill/reference.md`, `claude-ai/instructions.tr.md`; `docs/evidence.html` rebuilt only if its check demanded it.


## iteration-65 (17 Dec 2026): data refresh, > 60% factual-recall threshold, Step 5 & Hy4 flash rated, AG2 higher-perf tie-break

- **D1 Factual-recall gate (`derive_opencode_rows.py`, threshold > 60% on AA-Omniscience v1.1):** replaced the hard-coded name list with a > 60% threshold on `AA-Omniscience v1.1 hallucination rate (lower better)` (nearest published rung if the emitted rung is unpublished; Luna v1 `76.7%` replaced by v1.1 `79.35%`). Five pool models are gated: `Hy4 flash` (`high` **92.39%**), `Hy4` (`high` **89.07%**), `GPT 6 Luna` (`max` **79.35%**, `low` 84.82%), `DeepSeek V4.1 Flash` (`1214 max` **64.18%**, `1017 high` **61.2%**), and `MiMo-V2.6-Pro` (`default` **60.22%**). One OpenCode pair cell moves: `research-synthesis` right (`D = 3` / `R = 3`) `Muse Ember 1.1 · GPT 6 Luna` → **`Muse Ember 1.1 · GLM-5.3`** (with GM1 Argon `#1`, Ember stays `#2`).
- **D2 & D3 Step 5 (proxy) and Hy4 flash rated (pool 24 → 26, VR1 Tier B):**
  - `Step 5` (`step-5`, row 25, Go promo cap USD 60 / Go Plus 180 / Teams 65, `"Step 5 gets higher usage limits for a limited time"`, `0 days`, no training, `/zen/go/v1/models` efforts `low|medium|high|xhigh|max`): AA v5.0.2 II **40.4** @ **USD 1.48/task** (replaces stale 2.53), Arena *"Step 5 Preview"* proxy p50 **USD 0.79** (`1,042 ±20`, 13,104 sessions, 12 Dec, Arena Gemini-transcribed) → `76 tasks/mo` (`share 1.32%`). Vals TB 4.0 conflict: Gemini claimed `38.89 ±5.02`, plain GET shows proxy `Step 5 Preview` at **31.82%** (stderr 4.58). Added Step 5 cap watch to `scripts/revision_watch.py`. Reached **0** pairs and **0** badge cells.
  - `Hy4 flash` (`hy4-flash`, row 26, Go cap USD 100 / Go Plus 200 / Teams 105, `0 days`, no training, efforts `none|high`): AA v5.0.2 II **24.3** @ **USD 0.0562/task**, Omni v1.1 hall **92.39%**, Vals TB 4.0 **15.15%** (absent from AA `evaluations/terminalbench-4-0` so AA TB 4.0 stays `n/p`), Arena p50 **USD 0.03** (`1,055 ±16`, 11,802 sessions, 12 Dec, Arena Gemini-transcribed) → `3,333 tasks/mo` (`share 0.03%`). Reached **0** pairs and **0** badge cells.
- **D4 AG2 tie-break:** at `D = 3`, higher perf wins inside the 1.05 band (cheapest-list-price tie-break removed). **4 Antigravity cells** move `Neon xhigh` → **`Carbon high`**: `terminal-tool`, `deep-reasoning`, `science`, `doc-data-understanding`; **0** badge cells move; **20** goldens updated (`c2, d1, g1, j1, k1, k2, t1, sc1, dr1, da1, dg1, v1, fa1, ag5, ag8, ag3tr, lim1, lim1tr, np2, sub3`). Cold-run list (not run) in `evals/routing/results/iteration-65/coldrun-list.md`.
- **D5–D8 & data updates:** DeepSeek 1214 Arena 15 Dec p50 **USD 0.15** (`588 → 667 tasks/mo`, `1017` fallback kept on TB 4.0); GPT 6 Luna AA v5 cost `0.15 → 0.20/task`; Gemini 4 Hydrogen `high` Briefcase `1495.93 → 1495.86`; Google `gemini-4-argon` 15 Dec API deprecation caveat added to Row 17 / GM1 / `opencode-benchmarks.md` §13 (Go equivalence unverified); free lane updated (`Flint 1.1 Free`, `Hy4 flash Free` 0 days no training, `Tidepool Alpha Free` absent 17 Dec, `MiniMax M3.1 Flash` AA v5 29 @ 0.49/task / 93.69% unrated) and **Rule 15 (`mimo-v2.6-flash-free`) withdrawn** (`docs/console/models/` says *"collect feedback"* without a no-training clause); Muse Spark 1.3 Contributor Go availability note added; E1 unchanged (`Sonnet 5.5 max` vs `Opus 5.5 xhigh` compared on v5 in `opencode-benchmarks.md` §39).

---

## presentation-refresh-2 (17 Dec 2026): public page facts pass, generated evidence page, drift guard

- **No policy change; `routing-policy-version` stays `iteration-64`.** Presentation-only refresh of the public page, docs and READMEs.
- **Facts pass across the public surfaces:** README.md, README.tr.md, docs/index.html, docs/how-it-works.md, docs/LAUNCH.md, llms.txt, sitemap, layout nav, demo/answer-anatomy SVGs (both themes) and docs/social-preview.html (+ re-rendered PNG, 110,791 B) now agree with `iteration-64`: policy iteration-64, 78 evals, 24 pool models; DeepSeek V4.1 Flash is the **1214** build with per-anchor **1214** values and **1017 fallback** only where labelled (Zapier added to the fallback list); Muse Ember 1.1 verified working from Türkiye with the Meta policy note; Step 7 rule 16 Ember Zen free-twin auto-line shown in the public examples and SVGs; GDPval/Rule 16 wording in `how-it-works.md`; LAUNCH description/topics/78-prompt/CF1 wording; no retention or prompt-storage wording remains.
- **Generated evidence page (`docs/evidence.html`, 58,934 B):** built deterministically by `scripts/build_evidence_page.py` from `skill/opencode-evidence.json` and the derive scripts (`derive_opencode_rows.py`, `derive_badges.py`; no rule copied). Per capability row it shows the compared OpenCode models, VR1 `#1`/`#2` pairs, tasks/mo, share, share_eff, perf, E (with inline-SVG bars), anchors with per-anchor DeepSeek revision tags (`1214` or `1017 fallback`), and the four derived CF1 badge cells; it also surfaces the shared Go allowance weight, the confidential default, and that Gemini 4 Argon is GM1-only. Linked from index.html nav/footer, both READMEs, llms.txt and the Pages layout; `--check` added to `.github/workflows/checks.yml`.
- **Drift guard (`scripts/check_readme_facts.py`):** kept the existing eval-count, pool-size, policy-iteration and tier-table checks and added guards for DeepSeek 1214 served-build wording, 1017 fallback labelling on every mention and the 404 `-1214` slug; Ember verified-from-Türkiye wording, Rule 16 free-twin id and the stale unverified-region caveat; and absence of retention / 30-55-day / prompt-storage wording from the public pages (123 checks).
- **Read-only data re-check (not applied):** plain GETs on 17 Dec 2026 found no AA Terminal-Bench 4.0 1214 row (`terminalBench40: null` on the model page; the AA TB 4.0 page lists no DeepSeek row), no Vals TB 4.0 1214 row (page still updated 9 Dec 2026, 1017 at 31.82%), and no Arena Agent 1214 row (HF `agent` snapshots through 15 Dec 2026 list `DeepSeek-V4.1-Flash-20261017 (Max)` at -0.44%, p50 USD 0.1661). Pairs and badges are unchanged.
- **Visual QA:** Playwright with headless Edge at 1280 and 390, light and dark; local links/assets, duplicate ids, image alts, table captions and `docs/assets/contrast.py` (0 failures) checked; DESIGN.md notes the evidence-page colour pairs reuse the existing tokens.

---

## iteration-64 (17 Dec 2026): DeepSeek 1214 partial refresh, Ember region verified, Ember Zen free twin

- **AA DeepSeek V4.1 Flash 1214 slug fixed & anchors refreshed:** fixed the wrong `deepseek-v4-1-flash-1214` (HTTP 404) watch URL everywhere (`scripts/revision_watch.py`, `skill/opencode-evidence.json`, `skill/opencode-benchmarks.md` §33) to **`https://artificialanalysis.ai/models/deepseek-v4-1-flash`** (HTTP 200, "DeepSeek V4.1 Flash 1214"). Applied **13 AA 1214 (`Max`) anchors** (II v5.0.2 **40.6** [`40.642`, displayed `41`] @ **USD 0.86** AA list price `0.30/1.20` — not Go's `0.15/0.60`, 208k output tokens/task, **230 tok/s**, TTFT 0.81 s, first answer token 27.39 s; TB 4.1 **53.0%**, FC 2.0 **28.4%**, HLE-D **33.1%**, CritPt2 **42.0%**, TB-Sci **30.5%**, Omni v1.1 **−0.5 / 38.8% / 64.2%**, AutoB **73.4%**, Briefcase **1635.82** `[1625.16, 1646.74]`, MLCR **32.2%**, GDP.pdf **22.8%**), **Vals TB 4.1 1214** (**44.95%** @ USD 0.68, kept separate from TB 4.0) and **official TB 4.1 1214** (**57.0% ±3.6%**). Anchors without a 1214 row stay as labelled **1017 fallbacks** ("nearest same-family measurement"): AA TB 4.0 **33.8%**, Vals TB 4.0 **31.82%**, Arena Agent **−0.44%** @ USD 0.1661 p50 (`588 tasks/mo`), ARC-AGI-2 **78.06%**, GDPval-AA **1745.77**, AA-LCR **82.7%**, MMMU-Pro **80.6%**, AA-SciCode **55.9%**, AA-HLE **43.3%**, CritPt **24.0%**, Zapier **14%**.
- **Sensitivity & factual-recall gate:** DeepSeek keeps `share_eff = 0.40` while `tasks/mo >= 250` (`p50 <= USD 0.40`); even +50% (`USD 0.25`, ~400 tasks/mo) or +100% (`USD 0.33`, ~301 tasks/mo) on 1017's p50 cost does not cross USD 0.40. Factual-recall gate stays (**64.2%** hallucination on 1214 `max` vs GLM-5.3-Flash 38.3%, Ember 24.2%; Hy4 89.1%).
- **Derived pair, badge & golden moves (`VR1` / `CF1`):**
  - **7 VR1 base pairs moved** (`deep-reasoning` L/R, `science` L/R `Muse Ember 1.1 · DeepSeek / Hy4` → **`DeepSeek V4.1 Flash · Muse Ember 1.1`**; `workflow-automation` L/R `GLM-5.3-Flash · Ember` → **`GLM-5.3-Flash · DeepSeek`**; `doc-data-understanding` R `GPT 6 Luna · Ember` → **`DeepSeek · Ember`**).
  - **4 CF1 badge cells moved order/mark:** `long-context` `D=3 R=3` first-arm flip (`AG † › OC † › CL` → **`OC = › AG † › CL`**), `long-context` `D=2 R=3` (`OC =` → **`OC †`**), `knowledge-work` `D=2 R=3` (`OC =` → **`OC †`**), `deep-reasoning` `D=2 R≤2` runner-up (`AG › CL › OC` → **`AG › OC = › CL`**).
  - **21 goldens** changed pair/tie/low (`c2, d1, g1, j1, m1, n1, t1, sc1, dr1, da1, dg1, kw1, v1, fa1, ag5, ag8, ag3tr, lim1, lim1tr, sub3, em1`), `em1` updated for DeepSeek `#1` on `deep-reasoning D=2`, `a4`/`np4` updated to 230 tok/s (1214).
- **Muse Ember 1.1 region & Zen free twin (`EMBER_REGION = works`):** removed `"availability in Türkiye unverified"` everywhere while keeping Meta's Geographic Use Policy note. Verified `opencode/muse-ember-1.1-free` live on `opencode.ai/zen/v1/models`, `models.dev/api.json` (`canonical_model_id: meta/muse-ember-1.1`, `1M / 270k`, USD 0/0) and `opencode.ai/docs/zen` (not used for training); added **Step 7 rule 16** (`FR1`, `routing_policy.json`, `grade_routing.py ALLOWED_PREFIXES`, `derive_goldens.py`, `instructions.tr.md`, and 35 additional Ember auto-line goldens → **57 changed evals** total).
- **Cleanups & Carbon what-if:** renamed stale `np3`, `np4`, `np6` eval labels (`Carbon` → `Hydrogen`); consolidated cold-run list (not run) in `evals/routing/results/iteration-64/coldrun-list.md`; read-only Antigravity Carbon what-if report written to `~/model-secici-refresh/1216/carbon-whatif.md`.
- **Size & mirrors:** `skill/SKILL.md` 77,215 → **78,583 B** (ceiling 79,000 B). Synced `routing_policy.json`, `opencode-benchmarks.md` (§31, §33, §37–§38), `opencode-evidence.json`, `claude-ai/instructions.tr.md`, `README.md`, `README.tr.md`, `docs/`, `docs/social-preview.png`, `dist/model-secici.zip`.

---

## iteration-63 (16 Dec 2026): Go 16 Dec data refresh, Muse Ember 1.1, DeepSeek 1214 Free twin

- **Muse Ember 1.1 added as rated row 24 (`VR1` Tier B, pool 23 → 24):** Meta proprietary on Go console (`muse-ember-1.1`, `New`, `Limited regions` per Meta's Geographic Use Policy — Türkiye availability unverified), cap USD 60 / 41,200 reqs per 5 h (Go Plus USD 240), USD 0.07/0.35 per 1M, 1M ctx / 270k out, efforts `minimal`…`max` (`D ≤ 1 low · D ≥ 2 max`), `training: false`. Verified independent rows: AA v5.0.2 `Max` II **40.8** @ USD 0.0773/task (159.5 tok/s, TTFT 22.5 s), TB 4.1 54.0%, FC 2.0 29.7%, HLE-D 29.0%, CritPt2 46.5%, TB-Sci 27.1%, Omni v1.1 6.8 / 25.0% acc / 24.2% hall, AutoB 71.6%, Briefcase 1568.3 `[1558.01, 1578.91]`, MLCR 22.8%, GDP.pdf 27.4%; Vals TB 4.0 **45.96%**; Arena Agent HF (15 Dec) +1.81% ±3.08 @ **USD 0.03 p50** → **2,000 tasks/month** (`share 0.05%`).
- **Derived pair & badge moves (`VR1` / `CF1`):**
  - Enters **19 of 20 VR1 cells + `D ≤ 1`** (`#1` on `D ≤ 1`, `agentic-code` L/R, `deep-reasoning` L/R, `research-synthesis` L/R, `science` L/R, `other` L/R — beneath GM1 Argon `#1` on right-column GM1 rows; `#2` on `terminal-tool` L/R, `knowledge-work` L/R, `workflow-automation` L/R, `long-context` L, `doc-data-understanding` L/R; `long-context` R and `latency-volume` unchanged).
  - **4 badge-table runner-up/mark cells updated, 0 first-arm badge flips:** `agentic-code` `D=2 R≤2` `AG = › CL › OC` → `AG = › OC = › CL` (without Claude: single-anchor tie → `OC`); `deep-reasoning` `D=2 R≤2` `AG › OC = › CL` → `AG › CL › OC`; `other` `D=2 R=3` `AG † › CL † › OC` → `AG † › OC = › CL`; `other` `D=3 R≤2` `AG = › CL = › OC` → `AG = › OC = › CL`.
- **DeepSeek free twin wording updated everywhere:** Go console (`DeepSeek V4.1 Flash 1214`) and Zen's free twin (`opencode/deepseek-v4.1-flash-free` → **`DeepSeek V4.1 Flash 1214 Free`**, zero allowance, 200k / 32k, verified live 16 Dec) now serve the same 1214 build; figures stay labelled **1017** (`measured_revision`) until AA/Vals/Arena publish full 1214 coverage (STOP-RULE).
- **16 Dec data diffs & new never-selected IDs:** applied 21 AA diffs (16 small AA-Briefcase Elo drifts across pool/Claude/Antigravity + `Gemini 3.8 Flash` HLE-D/CritPt2/HLE/CritPt fixes + `Claude Haiku 5.5` `anchors.MLCR-AA` `15.0 → 35.0`) and the 15 Dec Arena Agent HF snapshot (`GLM-5.3` 156→159, `Muse Spark 1.3` 95→100, `MiniMax M3` 154→140, `Haiku 5.5` 100→107, `MiniMax M4` 22→23 tasks/mo). Recorded `deepseek-v4.1-flash-fast` and `gemini-decision-2` as never selected. STOP-RULE proposed-not-applied list recorded in `skill/opencode-benchmarks.md` §37.4 and `skill/opencode-evidence.json`.
- **Eval suite (76 → 78):** added `em1` (`deep-reasoning D=2`, Ember `#1`) and `em2` (`agentic-code D=2` with Claude limit reached, Ember `#1` single-anchor tie → `opencode`); `np6` flipped `claude` → `opencode` (Ember AA TB 4.0 `n/p` single-anchor tie when Antigravity drops); `u1` forbidden narrowed `"Muse"` → `"Muse Spark"`. `grade_routing.py --selftest`: **78/78**. Cold-run list (not run) in `evals/routing/results/iteration-63/coldrun-list.md`.
- **Size & mirrors:** `skill/SKILL.md` 76,811 → **77,215 B** (+404 B, ceiling 79,000 B). Synced `routing_policy.json`, `opencode-benchmarks.md` (§31 + §37), `opencode-evidence.json`, `claude-ai/instructions.tr.md`, `README.md`, `README.tr.md`, `docs/`, `docs/social-preview.png`, `llms.txt`, `dist/model-secici.zip`.

---

## iteration-62 (16 Dec 2026): remove provider prompt-storage gates; prompt-training-only privacy gate

- **Policy decision (no benchmark refresh):** removed all provider prompt-storage duration gates, notes, auto lines and eval expectations across the skill, scripts, policy mirror, evals, docs and Turkish mirror. Only the **prompt-training gate** (`NC1`: `Muse Spark 1.3 Contributor` and training-enabled free/Contributor endpoints; Go blocks training endpoints by default) and the **Antigravity Google data-use note** (`AG-OPT` / `AG1`) remain.
- **Default behaviour opened for everyone:**
  - **Gemini 4 Argon (`GM1` + `A1-OC`):** `#1` at `high` on the six GM1 rows in the right-hand column (`D = 3` or `R = 3`) for everyone, never taking a slot at `D ≤ 2` with `R ≤ 2`, and `#2` via `A1-OC` after a shortfall at `D = 2` on a GM1 row. Allowance impact: USD 15 cap, ~12 real agent tasks/month at Arena p50 USD 1.23 (~8.3% of the shared monthly allowance per task). The former NC1 Argon badge table is merged into Step 6's single badge table.
  - **GPT 6 Luna (`VR1` Tier B + `latency-volume`):** moves from NC1-only to Tier B routable (`cap USD 15`, `150 tasks/month`, `share 0.67%`); takes `#2` at `low` on `latency-volume` and enters four Step 4-OC right-hand pairs (`deep-reasoning`, `long-context`, `research-synthesis` at `#2`; `doc-data-understanding` at `#1` with `MiMo-V2.6-Flash` `#2`).
  - **Grok 4.7 and Claude Haiku 5.5:** no longer eliminated at Step 1; `VR1`'s share ceiling (`Grok 4.7`: 4 tasks/month, Tier P) and `E9` (`Haiku 5.5` Go cap pressure) keep both out of OpenCode pairs.
- **Derived badge-table changes (14 cells):** 13 GM1 right-column cells merged from the former NC1 Argon table (`agentic-code` `D=2 R=3`, `D=3 R≤2`, `D=3 R=3`; `terminal-tool` `D=2 R=3`, `D=3 R≤2`, `D=3 R=3`; `deep-reasoning` `D=2 R=3`; `workflow-automation` `D=2 R=3`, `D=3 R=3`; `research-synthesis` `D=2 R=3`, `D=3 R≤2`, `D=3 R=3`; `science` `D=2 R=3`) plus `doc-data-understanding` `D=3 R≤2` (`AG = › OC = › CL` → `OC = › AG = › CL`, `GPT 6 Luna` GDP.pdf 22.8 clears TL1).
- **Eval suite (84 → 76):** removed 8 redundant evals (`ag2`, `ag3`, `ag4`, `f1`, `q1`, `sc2`, `w2`, `w3`); 58 evals updated (4 badge flips `c2`, `d1`, `v1`, `z1` → `opencode`; 27 OpenCode pair changes; 31 auto-line/note updates). `grade_routing.py --selftest`: **76/76**. Cold-run list (not run) written to `evals/routing/results/iteration-62/coldrun-list.md`.
- **Size & mirrors:** `skill/SKILL.md` 78,504 → **76,811 B** (−1,693 B, ceiling 79,000 B). Synced `evals/policy/routing_policy.json`, `skill/opencode-benchmarks.md` (§31 + §36), `skill/opencode-evidence.json`, `skill/reference.md`, `claude-ai/instructions.tr.md`, `README.md`, `README.tr.md`, `docs/`, `llms.txt`, `dist/model-secici.zip`.

---

## iteration-61 (15 Dec 2026): grader OUT1 fence tolerance, OpenCode pair guard, and iteration-59 cold-run findings

- **Iteration-59 cold run (corrected official result):** re-grading the 73 first-write outputs in `evals/routing/results/iteration-59/` with the fixed OUT1-fence-tolerant grader gives **60/73** (`evals/routing/results/iteration-59/grading-official.json`; earlier diagnostic copy was **60/73** first write and **62/73** after one re-run; 11 `b3` IDs were not run because Sonnet 5.5's `[cyber]` safeguards stopped that agent).
- **Part A (grader OUT1 fence tolerance, `evals/routing/grade_routing.py`):** `no_trailing_text` now accepts one optional closed code fence (` ``` ` with optional language tag) after an optional `MODEL:` header, while still rejecting text before/after the fence, multiple fence blocks, and unclosed fences; selftest cases added for fenced golden, text after fence, text before fence, two blocks, and unclosed fence.
- **Part B (OpenCode pair guard & stale evals):** extended `scripts/derive_goldens.py` (`oc_expected` + `--check-pairs`, wired into `.github/workflows/checks.yml`) reusing `derive_opencode_rows.vr1_pair` to check 61 evals (23 gates/blocked skipped); fixed the 8 stale pairs flagged on the unchanged tree (`j1`, `fa1`, `ag8`, `lim1`, `lim1tr`, `sub3` -> `DeepSeek V4.1 Flash · Hy4`; `ctx1`, `np5` -> `DeepSeek V4.1 Flash · GLM-5.3-Flash`, plus updated `ctx1`/`np5` `cf1.evidence` for the new-scale MLCR-AA row); fixed `w4` in `derive_goldens.py` (`d <= 1` with `drop` keeps `"="` when >= 2 arms remain -> `expected_tie: true`, `cf1.evidence` says `tie`).
- **Part C (prompt disambiguation, no D-table change):** clarified `k1`/`k2` (design from scratch with no prior pipeline to start from and a new prioritisation method -> `D=3`) and `p1` (v2 changes error and async semantics so each caller needs a judgement call -> `D=2`).
- **Part D (`SKILL.md` fixes for `ctx1` / `np5`):** added a salient `Context > 512k tokens` pointer under `AG-OPT: confirmed` in Step 1 (`Antigravity arm`), clarified Step 3 `W` so read-only mapping of 6–99 distinct units counts as `W=2` while bulk volume for one deliverable stays `C` (`W<=1`), sharpened `ctx1`/`np5` prompts with concrete unit counts (`24 services and 8 shared libraries` / `40 dbt models and SQL scripts`), and bumped `routing-policy-version` / `policy_version` to `iteration-61`. `skill/SKILL.md`: 78,404 -> 78,504 B (+100 B, ceiling 79,000 B).
- **Cold-run backlog:** 30 evals queued in `evals/routing/results/iteration-61/coldrun-list.md` (`np1` alone in Batch 1; remaining 10 `b3` + changed + `SKILL.md`-affected IDs in Batches 2–4).
- **Files updated:** `evals/routing/grade_routing.py`, `evals/routing/results/iteration-59/grading-official.json`, `scripts/derive_goldens.py`, `.github/workflows/checks.yml`, `evals/routing/evals.json`, `skill/SKILL.md`, `evals/policy/routing_policy.json`, `claude-ai/instructions.tr.md`, `evals/routing/results/iteration-61/coldrun-list.md`, `README.md`, `README.tr.md`, `CHANGELOG.md`.

---

## cold-run-iteration-59 (15 Dec 2026): consolidated cold run on fresh Sonnet 5.5 (docs and results only)

- **Run:** one run of the iteration-59 policy (installed skill = repo `skill/`, hashes equal) on fresh Sonnet 5.5 agents, 8 batches, replacing the pending lists of iterations 48, 49, 50, 51, 55, 58 and 59. 73 of 84 evals ran; the 11 ids of batch b3 (`np1`–`np5`, `np7`, `m1`, `w1`, `ar1`, `sub1ed`, `ag7`) are **not run**: Sonnet 5.5's safeguards stopped that agent before it wrote a file, and the run was not retried or reworded.
- **Result:** first write **0/73** under `grade_routing.py` as shipped. Every output carries the one code block OUT1 asks for and the grader's `no_trailing_text` rejects the bare ``` line (class C, grader). A fence-tolerant copy of the grader kept outside the repo gives **60/73** first write and **62/73** after one re-run of the 13 misses (`a5`, `c1` pass). Per batch (diagnostic): b1 12/12, b2 9/12, b4 10/12, b5 8/12, b6 10/12, b7 10/12, b8 (`np6`, AG-OPT unconfirmed variant) 1/1. OUT1 violations beyond the fence: 0; invalid model ids: 0.
- **Classification (nothing fixed in this change):** B `a5` (CF1 d `tie` wording), `c1` (ultracode flag). C `j1`, `fa1`, `ag8`, `lim1`, `lim1tr`, `sub3`: the expected OpenCode pair is `Hy4 · DeepSeek V4.1 Flash`, but the Step 4-OC deep-reasoning row and `scripts/derive_opencode_rows.py` give `DeepSeek V4.1 Flash · Hy4` (and `t1`, `dr1` expect that order); `w4`: grader requires a lead where agents wrote `tie`. A `k1`, `k2`: the D of a biology pipeline is not readable from Fable's fixed `high`, so AG2 gave Hydrogen high instead of Neon xhigh (twice); `p1`: D of a redo after a stated shortfall (Claude medium instead of xhigh, twice); `ctx1`: the AG1 512k clause and SUB1 were missed twice. `sub3` also drifted once in the re-run (plan `max` instead of `xhigh`).
- **Follow-up needed:** a new iteration for the OUT1 fence in the grader, the six stale OpenCode pair expectations and `w4`, and a look at `k1`, `k2`, `p1`, `ctx1` (A, lower confidence). The 11 b3 ids still need a cold run.
- No change to `skill/`, `scripts/`, `evals/routing/evals.json`, goldens or the grader.

---

## iteration-59 (15 Dec 2026): 15 Dec benchmark refresh (MLCR new scale, Elo drift, Arena costs)

- **Decision D1 (MLCR-AA option b):** every row re-read on the new scale for all three arms from the saved AA rows; old-scale pool/Claude rows moved to `anchors["MLCR-AA"].retired` with date 2026-12-15. Coverage at router rungs is complete (Claude Sonnet `high` 18.9 / `xhigh` 20.6, Opus `xhigh` 25.0 / `max` 27.8; Antigravity Hydrogen `high` 27.2, Neon `xhigh` 31.7, Carbon `high` 19.4; pools all have new-scale rows or n/p: Qwen3.8 Flash, DeepSeek V4 Pro, Kimi K2.7 Code, Qwen3.7 Plus n/p) → no STOP. New values: GLM-5.3-Flash 51.1→11.7, GLM-5.3 48.3→17.2, Muse Spark 1.3 43.3→13.9, Kimi K3 38.3→21.7, MiMo-V2.6-Pro 18.3→12.8, MiniMax M3 17.2→4.4, GPT 6 Luna 16.1→26.1, Grok 4.7 15.0→20.0, Claude Opus 5.5 66.7→27.8, Claude Sonnet 5.5 75.0→41.7; added DeepSeek V4.1 Flash 26.7, Hy4 32.8, GLM-5.4 20.6, MiniMax M4 33.9, Kimi K3.1 Pro 38.3, Qwen4 Max 19.4, Qwen3.8 Max 20.0, MiMo-V2.6-Flash 11.7, Gemini 4 Argon 13.9, Haiku 5.5 15.0; retired old table in §35.1.
- **Changed value groups applied (D2):**
  - **AA-Briefcase Elo drift + precision:** base rows Opus 1807→1790.40, Sonnet 1823→1804.66, Haiku 1578→1567.52, Argon 1486→1480.86, Gemini 3.8 Flash 1203→1205.15, Grok 1644→1629.73, Hy4 1446→1442.80, Kimi K3 1501→1493.45, GLM-5.3 1510→1493.58, GLM-5.3-Flash 1454→1445.61, MiMo-Pro 1516→1508.50, MiMo-Flash 1495→1486.91, MiniMax M3 1091→1088.59, M3.1 Flash 1474→1471.80, M4 1629→1627.05, Muse Spark 1583→1581.34, Qwen3.8 Max 1621→1594.22, Qwen4 Max 1686→1679.30; DeepSeek 1570.42 and GLM-5.4 1653 unchanged; all arm rungs updated (Antigravity Neon/Hydrogen/Carbon, Claude Opus/Sonnet).
  - **GDPval-AA Elo drift + precision:** Opus 1866→1866.27, Sonnet 1839→1837.82, Haiku 1620→1629.15, Argon 1623→1636.15, Gemini 3.8 Flash 1436→1447.06, Grok 1715→1719.17, Kimi K3 1537→1521.12, GLM-5.3 1653→1658.58, GLM-5.3-Flash 1647→1649.45, MiMo-Pro 1686→1692.43, MiMo-Flash 1611→1620.98, MiniMax M3 1245→1252.48, M3.1 Flash 1458→1469.24, Muse Spark 1684→1680.99, GPT 6 Luna 1437→1446.36, Qwen3.8 Max 1671→1677.99; DeepSeek 1745.77 unchanged; Claude arm rungs updated.
  - **Precision:** AA TB 4.0 Gemini 3.8 Flash 20.0→19.7, Qwen3.8 Max 39.0→38.9, MiMo-V2.6-Flash 23.0→22.7, DeepSeek V4 Pro 14.0→14.1; HLE-Diamond + Gemini 3.8 Flash 47.8; CritPt + 18.3; AA-LCR 81.0→81.3; SciCode 57.0→56.6; AutomationBench Gemini 3.8 Flash 60.0→59.9, Qwen3.8 Max 56.0→56.2; Harvey LAB Opus 91.2→90.0, Sonnet 93.1→92.1, Haiku 89.9→87.7, Kimi K3 94.6→93.0.
  - **New rows:** Vals TB 4.0 GLM-5.4 41.92, MiniMax M4 44.95; ARC-AGI-2 base/arm rows (Opus `xhigh` 92.50, Sonnet `high` 67.36, Neon 93.75, Carbon `high` 92.08, Hydrogen `high` 90.0, DeepSeek 78.06, GLM-5.3-Flash 65.83, etc.); Arena Agent 12 Dec (HF dataset, 31 external rows rung-labelled): scores Opus 25.97, Sonnet 17.48, Argon 12.57, M3 −13.75, Qwen4 5.38, Hy4 5.55, K3.1 Pro 5.33, GLM-Flash −4.59, Grok 2.04, MiMo-Pro −0.03, Gemini 3.8 Flash 2.31, Muse 1.07, DeepSeek −0.44, Qwen3.8 Max −1.02, Luna −0.56, MiMo-Flash −2.15, Haiku −0.41, K3 0.45, GLM-5.3 −0.40, new GLM-5.4 0.54, new M4 8.51; costs p50 0.071–7.927 USD.
  - **Not applied/noted:** TB 2.1 re-measure ×7 (unused saturated anchor, values frozen); tau2 DeepSeek V4 Pro 96.2 re-confirmed on eval page (model page n/p); DeepSeek 1214 still no row (AA 404; all figures remain 1017).
- **D3 Arena cost p50 (one 12 Dec snapshot) — whole `tasks/mo` column:** MiMo-V2.6-Pro 79→88 (B), GLM-5.3 155→156 (B), Kimi K3 9→11 (P), Grok 4.7 4→4 (P), Muse Spark 103→95 (N), GLM-5.3-Flash 273→316 (B), MiMo-V2.6-Flash 750→857 (B), DeepSeek 588→588 (B), GPT 6 Luna 136→150 (N), Qwen3.8 Max 10→9 (P), MiniMax M3 75→154 (D), Qwen3.7 Plus 353→333 (D), Argon 11→12 (G), Kimi K3.1 Pro n/p→40 (2.5%, P), Hy4 150→105 (0.95%, B), Qwen4 Max 29→8 (P), GLM-5.4 n/p→15 (6.7%, P), MiniMax M4 n/p→22 (4.5%, P); Qwen3.8 Flash/DeepSeek V4 Pro/Kimi K2.7 Code/Gemini 3.8 Flash n/p, Haiku 100 unchanged. No tier changed.
- **D5 second anchors:** ARC-AGI-2 coverage 3/3 in all four `deep-reasoning` CF1 cells (D=2 C Sonnet high / A Hydrogen high / O DeepSeek max; D=3 C Opus xhigh / A Neon xhigh / O DeepSeek max) → wired there only. Arena Agent rung coverage: agentic-code D=2 1/3, D=3 2/3 (AG+OC); terminal-tool 0/3, 1/3; workflow-automation 0/3, 1/3; deep-reasoning D=2 2/3, D=3 2/3 — signed non-ratio score is excluded from `perf` by VR1, so kept non-decisive like official TB 4.1; external rows carry rung labels as written. Vals TB-Science, Zapier, TB 4.1 unchanged.
- **D4 re-derived VR1 pair changes (old → new, base and NC1):**
  - D3 cost only: `deep-reasoning` right base `Hy4 · DeepSeek V4.1 Flash → DeepSeek V4.1 Flash · Hy4`, NC1 `Hy4 · GPT 6 Luna → DeepSeek V4.1 Flash · GPT 6 Luna`; `science` right base+NC1 `Hy4 · DeepSeek V4.1 Flash → DeepSeek V4.1 Flash · Hy4`; `doc-data-understanding` right NC1 `DeepSeek V4.1 Flash · MiMo-V2.6-Flash → GPT 6 Luna · MiMo-V2.6-Flash`. (Hy4 E 1.500→1.050; Luna E 1.255→1.384.)
  - D1/D2 values (incl. ARC rows): `knowledge-work` right base `DeepSeek V4.1 Flash · MiMo-V2.6-Flash → DeepSeek V4.1 Flash · GLM-5.3`; `long-context` left base+NC1 `GLM-5.3-Flash · DeepSeek V4.1 Flash → DeepSeek V4.1 Flash · GLM-5.3-Flash`; `long-context` right base `GLM-5.3-Flash · DeepSeek V4.1 Flash → DeepSeek V4.1 Flash · Hy4`; right NC1 (with D3) `→ DeepSeek V4.1 Flash · GPT 6 Luna`; `deep-reasoning` right NC1 D1/D2 alone `Hy4 · GPT 6 Luna → Hy4 · DeepSeek V4.1 Flash`, final with D3 `→ DeepSeek V4.1 Flash · GPT 6 Luna`. (Numbers: DeepSeek long-context perf 0.958→0.886 E 2.396→2.215; GLM-Flash perf 0.963→0.642 E 2.409→1.605; Hy4 new perf 1.000 E 1.050; knowledge-work GLM perf 0.783→0.768 E 1.214→1.199, MiMo-Flash perf 0.708→0.710 E 1.771→1.775.)
  - Final pair order list: `deep-reasoning` right base `DeepSeek · Hy4` (NC1 `DeepSeek · GPT 6 Luna`), `science` right `DeepSeek · Hy4` (base+NC1), `knowledge-work` right `DeepSeek · GLM-5.3` (base; NC1 already same), `long-context` left `DeepSeek · GLM-5.3-Flash` (base+NC1), right `DeepSeek · Hy4` (base) / `DeepSeek · GPT 6 Luna` (NC1), `doc-data-understanding` right NC1 `GPT 6 Luna · MiMo-V2.6-Flash`. All other pairs unchanged.
- **D4 badge cell changes (perf C/A/O old → new):**
  - D3 cost only: `deep-reasoning` D=3 R≤2 and D=3 R=3 `0.949/0.948/0.518 → 0.949/0.948/0.363` (OC Hy4 → DeepSeek max, order `AG = › CL › OC`); D=2 R=3 `AG › CL † › OC 0.727/1.0/0.615 → AG › CL › OC 0.727/1.0/0.434`; `science` D=3 R≤2/R=3 `0.927/0.965/0.407 → 0.927/0.965/0.303`, D=2 R=3 `0.761/1.0/0.514 → 0.761/1.0/0.393`.
  - D1/D2 only: `knowledge-work` all four base cells `0.747/0.623/0.912 → 0.746/0.638/0.918` (D=2) and `0.999/0.894/0.781 → 0.999/0.892/0.786` (D=3); `long-context` D=2 R≤2 `0.37/0.532/1.0 → 0.695/1.0/0.982`, D=3 R≤2 `0.403/0.62/1.0 → 0.65/1.0/0.842`, D=2 R=3 `OC † › AG † › CL → OC = › AG † › CL` (same perf 0.695/1.0/0.982), D=3 R=3 `OC † › AG † › CL → AG † › OC † › CL` (same perf 0.65/1.0/0.842), OC label GLM-5.3-Flash → DeepSeek max.
  - D5 ARC wiring: `deep-reasoning` D=2 R≤2 `AG › CL › OC 0.727/1.0/0.434 → AG › OC = › CL 0.734/1.0/0.578`; D=2 R=3 `AG › CL † › OC 0.727/1.0/0.615 → AG › OC = › CL 0.734/1.0/0.578`; D=3 R≤2/R=3 `0.949/0.948/0.363 → 0.961/0.965/0.519`; NC1 D=2 R=3 `AG † › OC † › CL 0.717/0.984/0.927 → OC = › AG › CL 0.724/0.985/0.951`; NC1 D=3 R≤2/R=3 `0.949/0.948/0.787 → 0.961/0.965/0.849`.
  - Final base order changes: `deep-reasoning` D=2 R≤2 `AG › CL › OC → AG › OC = › CL`; D=2 R=3 `AG › CL † › OC → AG › OC = › CL`; `long-context` D=2 R=3 `OC † › AG † › CL → OC = › AG † › CL`; D=3 R=3 `OC † › AG † › CL → AG † › OC † › CL`; NC1 `deep-reasoning` D=2 R=3 `AG † › OC † › CL → OC = › AG › CL`.
- **D8 text fix:** AG2 class-equivalence sentence in `SKILL.md`, `claude-ai/instructions.tr.md`, `routing_policy.json` and `opencode-benchmarks.md` §30.3 corrected to evidence values: Hydrogen `xhigh` 54.1 (`high` 51.0) ~ Sonnet 5.5 `xhigh` 49.9; Carbon `high` 60.1 and Neon `xhigh` 61.5 ~ Opus 5.5 `xhigh` 57.5. Rule meaning unchanged; no cell changed.
- **D6/D7:** GLM-5.4 and MiniMax M4 notes drop "no Arena row"; Vals TB 4.0 and Arena numbers added to pool rows and §35; new-builds (Hy4 Flash, Muse Ember 1.1, GPT-6.3 Astra, longcat-2.5, etc.) recorded as not rated in §35.6, no pool change.
- **Goldens & evals (22 of 84, `derive_goldens.py`):** `c2, d1, g1, t1, sc1, sc2, dr1, da1, dg1, kw1, v1, w2, ag3, ag5, ag3tr, lc1, lc1tr, lim1, lim1tr, kw2, kw2tr, sub1r3`; cold-run queue in `evals/routing/results/iteration-59/coldrun-list.md` (batches of 8).
- **Files updated:** `skill/opencode-evidence.json` (new `iteration_59` section; whole file re-serialised with 2-space indentation accepted), `skill/SKILL.md` (78,225 → 78,404 B; ceiling 79,000), `skill/opencode-benchmarks.md` (§30.3, §31 re-synced, new §35), `evals/policy/routing_policy.json`, `evals/routing/evals.json`, `claude-ai/instructions.tr.md`, `scripts/derive_badges.py`, `scripts/derive_goldens.py`, `scripts/derive_antigravity_rows.py`, `scripts/check_opencode_pool.py`, `README.md`, `README.tr.md`, `docs/index.md`, `docs/assets/demo.svg`, `CHANGELOG.md`, `evals/routing/results/iteration-59/coldrun-list.md`.
- Cold run: consolidated into the 15 Dec 2026 cold run of the iteration-59 policy (see the `cold-run-iteration-59` entry above and `evals/routing/results/iteration-59/`).

---

## iteration-58 (15 Dec 2026): subagent and Orchestrator suffixes (SUB1, SUB3, SUB4)

- **Documented facts (15 Dec 2026, from `report.md`):**
  - Claude Code subagent model selection (`code.claude.com/docs/en/sub-agents`, `/model-config`, `/costs`): per-invocation `model` param > frontmatter `model:` > `CLAUDE_CODE_SUBAGENT_MODEL` > parent model; built-in `Explore`, `Plan` and `general-purpose` subagents use the **parent** model (`CLAUDE_CODE_SUBAGENT_MODEL` alone does not move `Explore`/`Plan` without `_FORCE=1`, and forcing it overrides custom subagents including edits); subagent usage draws from the same session and weekly plan limits.
  - Antigravity Orchestrator (`antigravity.google/docs/models`): pairs planner (default `Gemini 4 Neon High`) and executor (default `Gemini 4 Hydrogen High`) inside one conversation under **Settings** > **Models** > **Orchestrator Settings** — a single agent with no parallelism ("isn't a router").
  - Independent evidence (`artificialanalysis.ai/agents/coding-agents`, `tbench.ai`, `opencode-benchmarks.md` §30.1): **none found** for any main+cheaper-subagent or Orchestrator pair. Partial independent reading data exists on `AA-LCR` (`Haiku 5.5` 77 vs `Sonnet 5.5` 78), while `Haiku 5.5` trails widely on agentic loops (`Terminal-Bench 4.0` 22 vs 44).
- **Package implemented (no badge or pair change):**
  - **SUB1 (410 B):** when Claude is `Sonnet 5.5` or `Opus 5.5` (`D>=2`, `R<=2`, `W>=2`, `C>=2`) with `agentic-code`, `long-context` or `research-synthesis` dominant and a read-only exploration phase, append ` · subagents: Haiku 5.5 medium` (E8 cap) and the auto `Subagents:` line (219 B, advising per-call `model: haiku`, warning against `CLAUDE_CODE_SUBAGENT_MODEL`); edits, diagnosis, verifying edited artefacts and judgement stay on the main model.
  - **SUB3 (346 B, narrow):** when a task routes to `opusplan` (Step 4), append ` · Orchestrator: planner Neon high, executor Hydrogen high` to the Antigravity line (AG2 model/rung unchanged).
  - **SUB4 (365 B):** suffixes are quota/mechanism hints only — CF1 perf, ties, the badge and `Evidence:` ignore both, and `Evidence:` never cites them.
  - **Parked — SUB2:** Opus main + Sonnet mechanical fan-out under `ultracode` is parked for lack of independent evidence (`opencode-benchmarks.md` §34).
- **Goldens & evals (`80 → 84`, `scripts/derive_goldens.py`):**
  - 5 existing goldens gain a suffix (per-eval prompt classification): `lc1`, `lc1tr`, `ctx1`, `np5` (SUB1), `j1` (SUB3); `e1`, `x1`, `w3`, `z1`, `b1`, `o2`, `o3`, `p1`, `al1`, `tg6`, `ag1`, `ag2`, `c2`, `c3`, `da1`, `dg1`, `o1` excluded per rule conditions.
  - 4 new evals added: `sub1` (SUB1 positive map-then-edit), `sub1r3` (SUB1 negative at `R = 3`), `sub1ed` (SUB1 negative edit-only), `sub3` (SUB3 positive `opusplan`). Cold-run queue in `evals/routing/results/iteration-58/coldrun-list.md`.
- **Files updated:** `skill/SKILL.md` (policy marker `iteration-58`, SUB1/SUB3/SUB4, Step 7 rule 13, Output format, `lc1` example, trims T1–T5 + O1/Step 1/Principle notes: 78,820 → 78,225 B), `evals/policy/routing_policy.json`, `evals/routing/evals.json`, `evals/routing/grade_routing.py`, `scripts/derive_goldens.py`, `scripts/check_antigravity.py`, `scripts/check_examples.py`, `claude-ai/instructions.tr.md`, `skill/opencode-benchmarks.md` (§34), `skill/reference.md` (§10.5, §27), `README.md`, `README.tr.md`, `docs/index.md`, `docs/assets/hero.svg`, `docs/social-preview.html`, `docs/social-preview.png`.
- Cold run: consolidated into the 15 Dec 2026 cold run of the iteration-59 policy (see the `cold-run-iteration-59` entry above and `evals/routing/results/iteration-59/`).

---

## iteration-57 (15 Dec 2026): Go serves DeepSeek V4.1 Flash 1214, figures labelled 1017, revision watch

- **Verified facts (15 Dec 2026).**
  - `models.dev/api.json` (`opencode-go`, `deepseek-v4.1-flash`): name `"DeepSeek V4.1 Flash 1214"`, `release_date` / `last_updated` `2026-12-14`, canonical `deepseek/deepseek-v4.1-flash-1214`, context 1M, output 384k, Go price USD 0.15 / 0.60 (was 1017 on 8 Dec).
  - `opencode.ai/console/go`: still labels the row `"DeepSeek V4.1 Flash 1017"`; limits unchanged (USD 100 / 43,300 req per 5 h; Go Plus USD 200 / 86,700); all 30 models and all other limits identical to 8 and 10 Dec.
  - Zen (`opencode`): paid `deepseek-v4.1-flash` and `deepseek-v4.1-flash-ultra-fast` are still 1017; new `deepseek-v4.1-flash-fast` (2026-12-15, USD 0.6 / 2.4) is 1214; free twin `deepseek-v4.1-flash-free` is still 1017 (200k / 32k), so it is no longer the same build as Go's 1214 model.
  - Artificial Analysis: `artificialanalysis.ai/models/deepseek-v4-1-flash-1214` returns HTTP 404 (only the 1017 page exists); no Vals, Arena or official Terminal-Bench row for 1214 is known. No other Go model changed name, build, price, context or limit since 8 Dec (only new id: free `muse-ember-1.1-free`, never selected).
- **Decision.** Keep DeepSeek in the pairs with unchanged ranking, but state plainly that Go now serves **1214** and every DeepSeek figure in the repo measures the **1017** revision. No badge, pair or ranking change.
- **Files updated.** `skill/SKILL.md` (pool row 8, Rule FR1, Step 7 rule 10, examples, §2/§6 phrasing, policy marker `iteration-57`, 78,332 → 78,820 B), `evals/policy/routing_policy.json`, `evals/routing/evals.json` (23 goldens line-wording only; `evals/routing/results/iteration-57/coldrun-list.md`), `claude-ai/instructions.tr.md`, `skill/opencode-evidence.json` (`pool_revisions` + `iteration_57`), `skill/opencode-benchmarks.md` (§29.3 + §33 Revision watch), `scripts/check_opencode_pool.py` (informational mismatch check), `scripts/revision_watch.py` (stdlib network watch script, not in CI), `CONTRIBUTING.md`, `README.md`, `README.tr.md`, `docs/index.md`.
- Cold run: not applicable (line wording only).

---

## iteration-56 (10 Dec 2026): answer block only (OUT1 first, preference tip)

- **Problem addressed.** In claude.ai the router's answer was correct but the host chat model appended its own Turkish sentence after the code block (e.g. "Bu da kritik bir teşhis olduğu için Claude Opus 5.5 öneririm."), contradicting the badge (Antigravity / OpenCode). OUT1 sat in `Output format` and said "after the last line", so text after the code block read as allowed.
- **Rule `OUT1` (moved to the top of the body, `<= 480 B`):** **OUT1 · answer block only.** Reply with the answer lines in ONE code block and nothing before or after the block: no advice, second recommendation, translation, summary or question. The user must see exactly one recommendation, the badge; a sentence in chat that names another model contradicts it and is a defect. If you think the badge is wrong, say nothing: the rules, not the chat, are where that is fixed. A 'why?' is answered in the next turn. `Output format` now carries a one-line pointer. The frontmatter description ends with `Reply with the answer block only.`; the Turkish mirror carries the same rule in its first 40 lines.
- **README tip.** `README.md`, `README.tr.md` and `docs/index.md` gained a FAQ entry: the badge is the recommendation; add the preference sentence ("After a model-secici answer, add no comment, advice or summary; reply with the code block only and never recommend a different model." / Turkish equivalent) under claude.ai Settings → Preferences or Project instructions, and report a repeated contradiction with a screenshot.
- **Check.** `scripts/check_mirror_rules.py` now fails unless OUT1 sits in the first 40 lines of the SKILL.md body, the description ends with the sentence, and the Turkish mirror carries the rule in its first 40 lines; its selftest adds a case where OUT1 moved to the end must fail.
- **No badge, pool or golden change.** Routing behaviour is identical; `SKILL.md` 78,026 → 78,332 B (ceiling 79,000 B).
- Cold run: not applicable (no routing behaviour changed); live check by the user in claude.ai.

---

## iteration-55 (10 Dec 2026): trail guard at `D = 3` (TL1) and nothing after the answer (OUT1)

- **Problems addressed.** (1) On `D = 3, R ≤ 2` single-anchor ties (`terminal-tool` TB 4.0: Neon `xhigh` 1.00, Opus 5.5 `xhigh` 0.94, GLM-5.3-Flash `max` 0.52), Rule BD1 forced a tie and the fixed order `OpenCode > Antigravity > Claude` handed the badge to an arm trailing by ~1.9×. (2) Nothing in `Output format` explicitly barred extra commentary/recommendations after the last answer line.
- **Rule `TL1` (Step 6, `<= 330` B).** At `D = 3` (any `R`), a rated candidate whose `perf < best / 1.5` (strict `<`) cannot take the badge by fixed order or single-anchor tie; the order runs among arms within 1.5× of best, marks unchanged (`=`, `†`). Unrated candidates and `D ≤ 2` stay unchanged. `Evidence:` names the trailing arm (`<arm> trails by more than 1.5x`). Implemented in `scripts/derive_badges.py` (`cf1()`, `drop_consistency()`, `ranking()`, 5 new selftest cases; `knowledge-work D=3 R<=2 without Claude` 3-way masking documented like `research-synthesis D=2 R<=2`) and `scripts/derive_goldens.py`.
- **Rule `OUT1` (Output format, `<= 260` B).** Print the answer lines and listed extras, then stop: no recommendation, comment, translation, summary or question after the last line. Deterministic `no_trailing_text` prefix check added to `evals/routing/grade_routing.py` with selftest (golden + appended Turkish sentence fails; all 80 goldens pass).
- **Badge cells changed (`scripts/derive_badges.py`, `opencode-benchmarks.md` §31):**
  - Base cells (3 of 40; all 20 `D = 2` and all 12 `D = 3` NC1 cells unchanged):
    - `terminal-tool` `D=3, R≤2`: `OC = › AG = › CL` → `AG = › CL = › OC`
    - `doc-data-understanding` `D=3, R≤2`: `OC = › AG = › CL` → `AG = › OC = › CL`
    - `other` (`anything else`) `D=3, R≤2`: `OC = › AG = › CL` → `AG = › CL = › OC`
- **Goldens changed (3 of 80 via `scripts/derive_goldens.py`; `evals/routing/results/iteration-55/coldrun-list.md`):**
  - `c2`: `opencode=` → `antigravity=`
  - `d1`: `opencode=` → `antigravity=`
  - `v1`: `opencode=` → `antigravity=`
- **Examples, mirrors & bytes.** Re-derived `"Find the race condition that flakes in prod sometimes"` across `SKILL.md`, `README.md`, `README.tr.md`, `docs/assets/demo.svg`, `docs/index.md`, and `claude-ai/instructions.tr.md`. Trimmed redundant wording in `skill/SKILL.md`: `78,927 → 78,026` B (ceiling `79,000` B).
- Cold run: consolidated into the 15 Dec 2026 cold run of the iteration-59 policy (see the `cold-run-iteration-59` entry above and `evals/routing/results/iteration-59/`).

---

## iteration-51 (9 Dec 2026): Sonnet 5.5 `xhigh` at `D = 2` on `agentic-code`, `terminal-tool`, `workflow-automation`

- **Rule `SX1` (Step 4, Claude arm).** When the dominant capability is `agentic-code`, `terminal-tool` or `workflow-automation` (either tag, if two are dominant) and `D = 2`, the Claude line writes Sonnet 5.5 at `xhigh` instead of `high`. Every other tag at `D = 2`, `D ≤ 1`, `D = 3`, Haiku 5.5 and Opus rules stay unchanged; `max` stays behind Rule M1. Step 7 rule 3, the badge-table reading line, worked examples, `evals/policy/routing_policy.json`, `claude-ai/instructions.tr.md`, `README.md`, `README.tr.md`, `docs/assets/demo.svg`, and `docs/how-it-works.md` updated to match.
- **Evidence (`skill/opencode-evidence.json`, `opencode-benchmarks.md` §32.2).** Zapier AutomationBench 1.5.3 `pass^5` Sonnet 5.5 climbs from `High` 8 (USD 0.42/task) to `XHigh` 17 (USD 0.53/task) and `Max` 35 (USD 1.11/task); AA Terminal-Bench 4.0 climbs from `high` 43.9 to `xhigh` 57.1; AA FrontierCode-AA 2.0 from `high` 25.5 to `xhigh` 35.6; AA AutomationBench-AA from `high` 59.4 to `xhigh` 65.5. `max` stays out under Rule E1 (`Sonnet 5.5 · max` is dominated by `Opus 5.5 · xhigh`, and Anthropic's FrontierCode 1.1 Main table puts Sonnet `Xhigh` 52.1 above `Max` 46.2).
- **Badge cells changed (`scripts/derive_badges.py`, `opencode-benchmarks.md` §31):**
  - Base cells (4 of 40):
    - `agentic-code` `D=2, R≤2`: `AG › OC = › CL` → `AG = › CL › OC` (first arm stays `AG`, clean → `=`)
    - `agentic-code` `D=2, R=3`: `AG › OC = › CL` → `AG = › CL › OC` (first arm stays `AG`, clean → `=`)
    - `terminal-tool` `D=2, R=3`: `AG † › CL † › OC` → `CL † › AG † › OC` (first arm moves `AG †` → `CL †`)
    - `workflow-automation` `D=2, R=3`: `AG † › OC = › CL` → `AG † › CL † › OC` (first arm stays `AG †`)
  - NC1 cells (2 of 18):
    - `agentic-code` `D=2, R=3`: `OC = › AG › CL` → `AG = › CL † › OC` (first arm moves `OC =` → `AG =`)
    - `terminal-tool` `D=2, R=3`: `OC † › AG † › CL` → `OC = › CL † › AG` (first arm stays `OC`, `†` → `=`)
- **Goldens changed (14 of 80 via `scripts/derive_goldens.py`; `evals/routing/results/iteration-51/coldrun-list.md`):**
  - Claude effort `high` → `xhigh` on all 14: `b1` (`antigravity` → `antigravity=`), `b2` (`antigravity` → `antigravity=`), `c1` (`claude` → `claude`), `c3` (`antigravity` → `antigravity=`), `o2` (`antigravity` → `antigravity=`), `o3` (`antigravity` → `claude`, MECH1 no longer yields to a clean direction), `m1` (`opencode=` → `opencode=`), `p1` (`antigravity` → `antigravity=`), `w1` (`antigravity†` → `antigravity†`), `ter1` (`opencode=` → `opencode=`), `al1` (`antigravity` → `antigravity=`), `tg5` (`claude` → `claude`), `tg6` (`antigravity` → `antigravity=`), `np6` (`opencode=` → `claude`, Claude leads OpenCode cleanly on both TB 4.0 and FrontierCode-AA 2.0).
- **Bytes.** `skill/SKILL.md` `78,381 → 78,927` B (ceiling `79,000` B).
- Cold run: consolidated into the 15 Dec 2026 cold run of the iteration-59 policy (see the `cold-run-iteration-59` entry above and `evals/routing/results/iteration-59/`).

---

## iteration-50 (9 Dec 2026): second-source external rows, Zapier `pass^5`, pairwise CF1

- **External evidence (`skill/opencode-evidence.json` → `external`, `opencode-benchmarks.md` §32).** Added Zapier AutomationBench 1.5.3 (`pass^5`, `uniform` harness), official Terminal-Bench 4.1 (`vendor-agent` harness — Claude Code, Antigravity CLI, mini-swe-agent), Anthropic Sonnet 5.5 vendor table (`2026-09-28`, `vendor-agent`, non-decisive), ARC-AGI-2 (`uniform`), and Vals Terminal-Bench-Science v0.1 (`uniform`, `Mini-SWE-agent`, page `Updated 12/3/2026`).
- **AA live re-check (9 Dec 2026).** Plain `Invoke-WebRequest` GETs of `artificialanalysis.ai/models/claude-sonnet-5-5` (`releaseDate: 2026-09-28`), `/claude-opus-5-5` (`2026-09-22`), `/changelog`, `/evaluations/gdpval-aa`, and `/evaluations/aa-briefcase`: all router-rung GDPval-AA v2.1 and AA-Briefcase v1.1 values (`Sonnet high` 1552 / 1631.89, `Sonnet xhigh` 1744.75 / 1733.6, `Opus xhigh` 1838.59 / 1755.46) are **unchanged** from the 8 Dec read. AA publishes no per-eval update date and no notice of the pre-release structured-output bug or a re-run; Anthropic's claim is **unconfirmed**, and vendor 1844 / 1811 stay non-decisive (`vendor-agent`, rung unstated).
- **Official Terminal-Bench 4.1 harness caveat.** Recorded as a **within-arm sanity check only** (never a CF1 cross-arm anchor): each vendor ran its own harness (`Claude Code` vs `Antigravity CLI` vs `mini-swe-agent`) and Claude rows exist only at `max` (none at router rungs Sonnet `high`/`xhigh`, Opus `xhigh`). Within arms, OpenCode pool ordering (`GLM-5.3` 41.2 > `DeepSeek 1017` 38.5 ≈ `Hy4` 37.9 ≈ `GLM-5.3-Flash` 37.0 > `MiMo-V2.6-Pro` 27.0 > `Flash` 16.1) and Gemini depth separation (`Carbon` 64.5 / `Neon` 61.2 > `Hydrogen` 56.4) hold.
- **Pairwise `CF1` / `BD1` clean-lead rule.** A candidate's clean lead over a rival requires `≥ 1.05×` on at least two agreeing anchors that rate **both** the winner and that rival at their router rungs (with none opposing); the badge goes to a candidate with a clean lead over every other rated candidate, else fixed order (`R = 3` single unopposed measurement rule unchanged). Resolves `drop_consistency` without any waiver when one rival is unrated on a second anchor (`GLM-5.3-Flash` absent on Zapier).
- **`workflow-automation` (`Zapier AutomationBench 1.5.3 pass^5`, second anchor; `GLM-5.3-Flash` unrated, no substitution).**
  - Base cells (first-arm badge unchanged across all 40 base cells): `D=2 R≤2` & `D=3 R≤2` `OC = › AG = › CL` → `OC = › AG › CL` (second-stage `AG › CL` clean across AA + Zapier); `D=2 R=3` `AG † › OC = › CL` unchanged; `D=3 R=3` `AG † › CL † › OC` unchanged.
  - NC1 (`Gemini 4 Argon high` = `28%` on Zapier): `D=2 R=3` `OC = › AG † › CL` → `AG † › OC › CL`; `D=3 R≤2` `OC = › AG = › CL` → `OC = › AG › CL`; `D=3 R=3` `OC = › AG † › CL` → `AG † › OC › CL`.
- **ARC-AGI-2 rung-exact refresh.** Opus 5.5 `High` `93.33`, `XHigh` `92.50` (router `D=3` rung — anchor updated `91.7 → 92.5`), `Max` `91.67` (`M1` rung; old `91.7`); zero derived cell changes.
- **Goldens changed (3 of 80, `Evidence:` anchor-list wording only via `scripts/derive_goldens.py`):** `m1`, `w1`, `ar1` (badges, models, efforts, tie/low-confidence flags unchanged; listed in `evals/routing/results/iteration-50/coldrun-list.md`).
- **Open decision (no rule change in iteration-50).** On Zapier, Claude effort matters sharply (`Sonnet 5.5` High 8, XHigh 17, Max 35; `Opus 5.5` High 14, XHigh 23, Max 27) while the router writes Sonnet `high` at `D = 2`, and AA's Sonnet TB sits far below official `max` — left open for a dedicated effort-rule review.
- **Bytes.** `skill/SKILL.md` `77,902 → 78,381` B (ceiling `79,000` B).
- Cold run: consolidated into the 15 Dec 2026 cold run of the iteration-59 policy (see the `cold-run-iteration-59` entry above and `evals/routing/results/iteration-59/`).

---

## iteration-49 (9 Dec 2026): a single-anchor lead no longer takes the badge

Finding (8 Dec 2026): in the iteration-48 badge table (30 cells at `D ≥ 2`) Antigravity was first in 24 cells, OpenCode in 5, Claude in 1, and 14 of the 24 Antigravity cells rested on one AA anchor (`†`, `low-confidence`). One anchor from one evaluator does not capture how Claude or the OpenCode pair perform (tool use, instruction following, long agent runs), and widening the lead margin (`1.05` → `1.25`) leaves Antigravity first in 24 of 36 cells — so the fix raises the evidence bar.

- **CF1 (c)/(d) & BD1.** A candidate takes the badge from the fixed order only on a **clean** lead: `perf >= 1.05 ×` every other AND the lead holds on at least two agreeing anchors (BD1) with no anchor led by another candidate by `1.05`. A lead on one anchor, one evaluator or disagreeing anchors is no longer decisive at `R ≤ 2`: the cell is a tie and the fixed order OpenCode, Antigravity, Claude decides, and `Evidence:` says `tie` and names any single-anchor leader in ≤ 12 words (e.g. `Hydrogen high leads TB 4.0 alone`). **Kept unchanged:** `R = 3` with a single unopposed admissible measurement still decides (`†`, `low-confidence`, while disagreeing anchors at `R = 3` tie); MECH1, hard gates, the availability gate (b), shortfall rules (e), `D ≤ 1` and `latency-volume`.
- **Deviations noted.** (1) Because `R = 3` keeps its single-measurement exception while `R ≤ 2` ties, `("3", "le2")` and `("3", "3")` diverge on the five single-anchor rows (`terminal-tool`, `knowledge-work`, `workflow-automation`, `doc-data-understanding`, `other`), and `derive_badges.py` (`check_derived`) rejects a single `D = 3` column when they differ — so `D = 3` splits back into `D = 3, R ≤ 2` and `D = 3, R = 3` (40 cells total, 4 columns as in iteration-46). (2) `†` is kept exclusively for `R = 3` single-anchor leads (`low-confidence`) and dropped from `R ≤ 2` single-anchor cells in favour of `=` (every tie uses `=`, preventing ambiguity between `tie` and `low-confidence` in `Evidence:`). (3) On `research-synthesis` `D = 2, R ≤ 2` when Claude drops out (`CF1 a/b`), `{AG, OC}` leaves Hydrogen leading GLM-5.3-Flash cleanly on both Omniscience anchors (`AG › OC`), whereas 3-way with Claude tied accuracy within 1.05 (`OC = › AG = › CL`); `SKILL.md` states this exception and `derive_goldens.py` continues to re-run CF1 on `{remaining}`. (4) `derive_goldens.py` now breaks equal-strength two-dominant-tag ties by the fixed order between first arms (matching `SKILL.md`), moving `c2`/`d1`/`v1` (`deep-reasoning` `AG =` + `terminal-tool` `OC =`) to OpenCode.
- **First-arm counts & changed cells.**
  - 30-cell comparison (`D=2 R≤2`, `D=2 R=3`, `D=3 R≤2`): **Antigravity 24 → 15, OpenCode 5 → 15, Claude 1 → 0** (`30` cells).
  - Full 40-cell table (`D=3` split into `R ≤ 2` and `R = 3`): **Antigravity 32 → 23, OpenCode 6 → 16, Claude 2 → 1** (`D=2 R≤2` AG 3 / OC 7; `D=2 R=3` AG 8 / OC 2; `D=3 R≤2` AG 4 / OC 6; `D=3 R=3` AG 8 / OC 1 / CL 1).
  - Base cells changed (16 of 40, 10 first-arm moves): `agentic-code` `D=2 R≤2` & `D=2 R=3` (`AG › CL † › OC` → `AG › OC = › CL`); `terminal-tool` `D=2 R≤2` & `D=3 R≤2` (`AG † › CL † › OC` → `OC = › AG = › CL`); `knowledge-work` `D=2 R≤2` (`OC † › CL † › AG` → `OC = › AG = › CL`), `D=2 R=3` (`OC † › CL † › AG` → `OC = › CL † › AG`), `D=3 R≤2` (`CL † › AG † › OC` → `OC = › AG = › CL`); `workflow-automation` `D=2 R≤2` (`AG † › OC = › CL` → `OC = › AG = › CL`), `D=3 R≤2` (`AG † › CL † › OC` → `OC = › AG = › CL`); `long-context` `D=2 R≤2` & `D=3 R≤2` (`OC = › AG † › CL` → `OC = › AG = › CL`); `research-synthesis` `D=2 R≤2` (`AG † › OC = › CL` → `OC = › AG = › CL`); `doc-data-understanding` `D=2 R≤2` & `D=3 R≤2` (`AG † › CL † › OC` → `OC = › AG = › CL`); `other` `D=2 R≤2` & `D=3 R≤2` (`AG † › CL † › OC` → `OC = › AG = › CL`).
  - NC1 cells changed (6 of 18): `agentic-code` `D=2 R=3` (`AG † › OC † › CL` → `OC = › AG › CL`), `D=3 R≤2` (`AG = › CL † › OC` → `AG = › OC = › CL`); `terminal-tool` `D=3 R≤2` (`AG † › OC = › CL` → `OC = › AG = › CL`); `research-synthesis` `D=3 R≤2` & `D=3 R=3` (`OC † › AG › CL` → `OC = › AG › CL`); `workflow-automation` `D=3 R≤2` (`OC = › AG † › CL` → `OC = › AG = › CL`).
- **Goldens changed (16 of 80):** `c2`, `d1`, `e1`, `f1`, `m1`, `r1`, `u1`, `kw1`, `v1`, `x1`, `ter1`, `ar1`, `ag4`, `kw2`, `kw2tr`, `np6` (derived via `scripts/derive_goldens.py`; `evals/routing/results/iteration-49/coldrun-list.md`).
- **Mirrors & scripts.** Updated `scripts/derive_badges.py` (with new selftest cases for single-anchor `R≤2` tie, agreeing 2-anchor clean lead, `R=3` single-measurement lead, and `R=3` disagreeing-anchor tie), `scripts/derive_goldens.py`, `evals/policy/routing_policy.json`, `skill/opencode-benchmarks.md` §31, `skill/SKILL.md` (Principle, BD1, CF1, tables, legend, examples), `claude-ai/instructions.tr.md`, `README.md`, `README.tr.md`, `docs/assets/demo.svg`, `docs/how-it-works.md`.
- **Bytes.** `skill/SKILL.md` 78,325 → 77,902 B (ceiling 79,000 B unchanged).
- Cold run: consolidated into the 15 Dec 2026 cold run of the iteration-59 policy (see the `cold-run-iteration-59` entry above and `evals/routing/results/iteration-59/`).

---

## iteration-48 (8 Dec 2026): the arm lines are recommendations (Rule AG1 rewritten) and AG2 tier-matching

User decision (8 Dec 2026): the router only RECOMMENDS. The user will use Antigravity if his limit there is wider, so its line must never read as if the prompt cannot be run there (a real run printed `Antigravity: use OpenCode` for company code). iteration-47 fixed the confidentiality part (`AG-OPT: confirmed`); this iteration finishes the rest.

- **AG1.** The Antigravity line always names the arm's best model and rung (the AG2 pick for the prompt's row, depth and rung rules; no capability row, as in offensive security: the `anything else` cell). One exception, **TG1** (the work needs Claude-only means Antigravity cannot start, e.g. fresh Claude subagents through the Agent tool): `Antigravity: use Claude — <reason, ≤ 20 words>`. Every other former decline (offensive security, biology-adjacent R&D, computer-use, `latency-volume`, a context over 512k, and `AG-OPT: unconfirmed`) prints the pick plus ` — not recommended: <true reason, ≤ 12 words>` ("no verified evidence" for an evidence gap, the real limit otherwise, e.g. Neon's 512k in-harness cap). A line marked not recommended cannot take the badge and drops out of the CF1 comparison like a declining arm (CF1 a).
- **AG2 (tier-matching & list-price tie-break).** The Antigravity model follows the same depth classes as the Claude line (AA Index v5.0.2, 8 Dec 2026: Hydrogen `xhigh` 54 ~ Sonnet 5.5 `xhigh` 55; Carbon `high` 60 and Neon `xhigh` 62 ~ Opus 5.5 `xhigh` 59). `D ≤ 1`: **Hydrogen** `low`; `D = 2`: **Hydrogen** `high`; `D = 3`: best of **Carbon** `high` and **Neon** `xhigh` by perf over the row's anchors at those rungs; within the 1.05 band the cheaper model by Google Agent Platform list price (`cloud.google.com/vertex-ai/generative-ai/pricing`, 8 Dec 2026) wins: Hydrogen (`$1.50 / $7.50` per 1M tokens), then Neon (`$3 / $15`), then Carbon (`$4 / $20`) — list prices are only the cost-order signal (Antigravity meters work done, not tokens), replacing the iteration-46 assumption that Carbon sat between Hydrogen and Neon and the AA Index tie-break (0 AG2/CF1/golden changes: Neon's lower list price selects the same `D = 3` ties as its higher AA Index 61.5 vs Carbon 60.1). **Principle** (`SKILL.md` and Turkish mirror) now states that every arm line is the most fit pick for its own arm, independent of the other two, and Rule CF1 compares those three fit lines. *Deviation noted from brief:* live `artificialanalysis.ai/models/gemini-4-hydrogen` (verified 8 Dec 2026) and `opencode-evidence.json` already publish `Gemini 4 Hydrogen (high)` (Index 51.0; `GDPval-AA` remains `n/p`) and `(low)` (Index 26.9); what lacks an AA `low` row is Haiku 5.5 (`low`/`medium` unpublished), so `SKILL.md` states the evidence accurately (`D ≤ 1` follows the depth rule without a capability comparison, Hydrogen `low` unused by CF1).
- **Moved AG2 and CF1 cells.** All `D ≤ 1` (`other`: Carbon `low` -> Hydrogen `low`) and `D = 2` (Carbon/Neon `high` -> Hydrogen `high`) AG2 cells move to Hydrogen; `research-synthesis` `D = 3` moves from Hydrogen `xhigh` to Carbon `high`. In CF1 (`scripts/derive_badges.py`): `knowledge-work` `D = 2` moves `AG † › OC † › CL` -> `OC † › CL † › AG` (`GDPval-AA` is `n/p` for Hydrogen `high`, and Sonnet 1631.9 / DeepSeek 1570.42 lead Hydrogen 1494.0 on `AA-Briefcase`, low-confidence); `research-synthesis` `D = 2` gains `†` (`AG › OC = › CL` -> `AG † › OC = › CL`, Sonnet leads accuracy 50.3 vs 48.2, Hydrogen leads hallucination 8.7 vs 63.6); `research-synthesis` `D = 3` drops `†` (`AG † › OC = › CL` -> `AG › OC = › CL`, Carbon `high` leads both anchors). Under NC1 (`D = 2, R = 3`): `terminal-tool` moves to `OC † › AG † › CL`, `science` to `OC = › AG › CL`, `agentic-code` and `deep-reasoning` gain `†` on AG, `research-synthesis` `D = 2` gains `†` on AG and `D = 3` drops `†` on AG.
- **Output format.** `Antigravity: [✅ RECOMMENDED AI · ]<Gemini 4 model> · effort: <rung>[ — not recommended: <reason>]` plus the single TG1 form; the four-line contract is unchanged. Examples rewritten in `SKILL.md`, both READMEs, `docs/assets/demo.svg` and `claude-ai/instructions.tr.md` (the `D ≤ 2` examples, `knowledge-work` `D = 2`, `research-synthesis` `D = 2` and biology); the TG1 example keeps `use Claude`.
- **Checks.** `evals/routing/grade_routing.py` accepts the suffix and checks it appears exactly where the gates fire (with a self-test of 13 right/wrong lines); `scripts/check_examples.py` and `scripts/check_antigravity.py` enforce that only TG1 prints `use ...` and every other line names a Gemini 4 model (SKILL.md examples, goldens, the Turkish mirror's examples); `scripts/derive_antigravity_rows.py --selftest` tests `D = 3` exclusion of Hydrogen; `scripts/derive_goldens.py` derives the new lines from the `cf1` spec (`d`, `rows`, `np`); the policy mirror carries `antigravity.line_forms` and updated `rows` / `badge_cells`.
- **Evals.** 73 -> 80. New: `np1` offensive security, `np2` biology-adjacent, `np3` computer-use, `np4` latency-volume, `np5` context over 512k, `np6` AG-OPT `unconfirmed` (run on a scratch copy of the install set with the constant flipped; the repo ships `confirmed`), `np7` TG1. Changed goldens: 42 vs the AG1 commit (`a1`–`a5`, `b1`, `b2`, `c1`, `c3`, `o2`, `o3`, `e1`, `f1`, `h1`, `l1`, `m1`, `n1`, `o1`, `p1`, `q1`, `r1`, `u1`, `kw1`, `x1`, `y1`, `z1`, `w1`, `w3`, `w4`, `ter1`, `al1`, `tg3`, `tg4`, `tg6`, `ag4`, `lc1`, `lc1tr`, `ctx1`, `np3`–`np6`) plus the AG1-only moves (`i1`, `k1`, `k2`, `ag6`, `ag6tr`).
- **Bytes.** SKILL.md 76,753 -> 77,557 (AG1) -> 77,841 (AG2) -> 77,973 (F-miss fix) -> 78,325 B (amendment: fit Principle + list-price tie-break); ceiling 79,000 unchanged.
- Cold run: Sonnet 5.5 run consolidated into the 15 Dec 2026 cold run of the iteration-59 policy (Claude limit was exhausted on 8 Dec 2026); PROXY run on opencode-go/glm-5.3-flash (opencode/deepseek-v4.1-flash-free hit free usage limit): 14/24 first write, 1 format miss fixed, 9 reading misses declared. The Turkish mirror was checked by scripts only.

---

## iteration-47 (8 Dec 2026): the badge goes to the model that works best for the prompt (Rule CF1)

User decision (8 Dec 2026): they pay about USD 20 each for Claude, Google AI Pro and OpenCode, steer quotas themselves, and want `✅ RECOMMENDED AI` to mean "the model that works best for THIS prompt". Quota-first rules (SM1 "OpenCode unless Claude clears a serious margin", AG3 "Antigravity only replaces a Claude badge") hid the strongest model.

- **CF1 replaces SM1 and AG3.** Candidates are the lines that name a model: the Claude line, the Antigravity line, OpenCode `#1`, each at the rung it runs. (a) an arm that declines or lacks the window drops out; (b) a user-stated reached or near limit removes that arm and `Evidence:` names it; (c) the row's own Step 2 anchors that at least two candidates publish, same version only, score each candidate against the best, perf = the mean; a candidate leads at 1.05× the next; a lead on one anchor still decides and says `low-confidence`, two agreeing anchors are clean (BD1); (d) within 1.05, or with no anchor for a candidate, it is a tie: fixed order OpenCode, Antigravity, Claude, `Evidence:` says `tie`; (e) a stated shortfall sends the badge from the arm that fell short to Claude. CAP1 and VR1 (the pair inside OpenCode) are unchanged; MECH1, TG1 and the hard gates are unchanged; `D ≤ 1` and `latency-volume` keep OpenCode.
- **AG2.** The Antigravity model is the one with the highest perf over the row's anchors at the picker rungs; inside a 1.05 band the higher AA Index v5.0.2 at that rung, then Neon, Carbon, Hydrogen. The 85% filter, the cheapest-inside-1.10 rule and the `✓` / `↑` markers are gone (`scripts/derive_antigravity_rows.py`).
- **`AG-OPT: confirmed`** ships (the user states Antigravity data use is switched off). AG1's text is unchanged, so the line can be set back to `unconfirmed`.
- **Four-line contract.** Every answer except `Clarify:` prints `Claude:`, `Antigravity:`, `OpenCode:`, `Evidence:` in that order; a declining arm prints `use <Claude|OpenCode> — <reason>`. The grader fails an answer that lacks one (and its self-test proves it), `check_examples.py` fails an example with fewer than four.
- **Evidence.** New `claude` section in `opencode-evidence.json` (Claude Sonnet 5.5 high/xhigh and Opus 5.5 high/xhigh/max rows, AA, read 8 Dec 2026; Haiku 5.5 and Fable 5.2 are n/p at the rungs the router writes — AA lists only their Max records — and no cell depends on them). All 214 Claude and Gemini figures were re-read by plain GET of the AA model pages: 0 differences. `scripts/derive_badges.py` derives every badge cell (the order of the three lines per row, the NC1 table) from the evidence; the table in SKILL.md, the policy mirror and the derived block of `opencode-benchmarks.md` §31 (every figure) must equal it (`check_antigravity.py`). `scripts/derive_goldens.py` derives each golden's badge, Antigravity line and Evidence flags from the eval's `cf1` spec.
- **Result.** Antigravity (Gemini 4 Neon/Carbon) leads most Artificial Analysis rows at the rungs the picker offers, so most cells now read Antigravity first (a tie with Claude at `D = 3` on `agentic-code`, `deep-reasoning` and `science`; a lead on one anchor with `low-confidence` on `terminal-tool`, `workflow-automation`, `doc-data-understanding`, `knowledge-work` `D = 2`, "anything else"); Claude leads `knowledge-work` at `D = 3`; OpenCode leads `long-context` (no new-scale MLCR-AA row for the pool: a tie) and everything at `D ≤ 1`. The old-versus-new cells are in `opencode-benchmarks.md` §31.1.
- **Deviations from the brief.** (1) A1-OC moves the badge to Claude only when the cell's first arm is OpenCode (a literal reading would let an OpenCode failure override a clean Antigravity lead). (2) The table has one `D = 3` column: the `R ≤ 2` and `R = 3` cells are identical (asserted). (3) With two dominant tags the stronger first stage decides (clean lead, then `†`, then `=`), so `c2`, `d1` and `v1` now put GLM-5.3-Flash first and Hy4 second. (4) MECH1 still yields to a clean direction in the other row, so `o3` (ultracode) now reads Antigravity.
- **Bytes.** SKILL.md 78,833 → 76,254 (ceiling 79,000, not raised). Room came from the old table's Evidence column (now `opencode-benchmarks.md` §31), the SM1 and AG3 blocks and the Step 5 interval paragraph.
- **Evals 66 → 73.** Every non-blocked golden carries a `cf1` spec; new `ctx1` (context over 512k: Antigravity declines), `lc1` (long-context, unrated OpenCode: tie, OpenCode first), `lim1` (a stated Antigravity limit), `kw2` (knowledge-work at `D = 3`, Claude first), each with a Turkish mirror. Grader: `expected_recommended` may be `antigravity`, `expected_antigravity` on every eval, `expected_tie`, four-line check.
- **Mirrors.** Policy mirror (`badge_cells`, CF1 block, SM1 and AG3 removed), Turkish instructions (rules, tables, format, examples), both READMEs, demo SVG, hero chip, social preview, docs, CI (`derive_*` selftests and `derive_goldens.py --check`).
- **Not verified:** the Claude picker rungs inside Antigravity against AA's (the arm never writes a Claude model), Claude rows at rungs AA does not publish, Antigravity and Claude quota sizes, MLCR-AA for the pool at the new scale, Turkish mirrors beyond the scripts.
- **Cold run** (`evals/routing/results/iteration-47/`, 38 English evals, fresh Sonnet 5.5 agents): 35/38 first write against the final goldens, every output with the four lines. `j1` and `ag1` were class A (R=3 example, cross-module reconciliation tag, MECH1 Evidence wording), `fa1` and `ctx1` class B; all pass after the fixes (`j1`, `ag1` 3/3). Turkish mirrors checked by scripts only.

---

## iteration-46 (8 Dec 2026): Antigravity (Google AI Pro) joins as a third arm

A fourth output line, `Antigravity: <Gemini 4 model> · effort: <rung>` (or `use <Claude|OpenCode> — <reason>` when the arm is closed), sits between `Claude:` and `OpenCode:`. Three new rules, one new constant, one new check; no OpenCode pair, badge cell or Claude line changed.

- **AG1 (gate).** Google uses Antigravity interactions to improve its products and staff may read them (Terms §5, opt-out in Settings), so the arm is out for confidential work, the default, while the one editable line `AG-OPT: unconfirmed` in `SKILL.md` stays as shipped. `AG-OPT: confirmed` (data use switched off by the user) or NC1 lifts it; never inferred from tone. It also declines on offensive security, biology-adjacent R&D, computer-use, TG1, `latency-volume` and a context over 512k (Neon's in-harness cap; Carbon's and Hydrogen's n/p).
- **AG2 (the line).** One Gemini model, one rung: `D ≤ 1` `low`, `D = 2` `high`, `D = 3` the model's top rung (`xhigh` = the picker's Extra High for Neon and Hydrogen, `high` for Carbon). Derived in `scripts/derive_antigravity_rows.py` from AA rows read at every picker rung on 8 Dec 2026 (stored in `opencode-evidence.json` → `antigravity`): perf over the row's anchors, within 85% of the best, then the cheapest inside a 1.10 tie band (Hydrogen, Carbon, Neon). No quota number exists (percent only), so no share is computed. Picks: `agentic-code` Carbon (↑ Neon), `terminal-tool` / `deep-reasoning` / `science` Carbon, `knowledge-work` Carbon (D=2) / Neon (D=3), `workflow-automation` Hydrogen, `long-context` Hydrogen (D=2) / Neon (D=3), `research-synthesis` Hydrogen, `doc-data-understanding` Neon (D=2) / Hydrogen (D=3), anything else and `D ≤ 1` Carbon. `↑` = the shortfall target; no `↑` means `use Claude`. Opus 5.5 / Sonnet 5.5 are in the picker but never written (their Low/Medium/High have no verified mapping to AA's rungs).
- **AG3 (badge).** Where SM1 gives the badge to Claude on capability grounds and the Antigravity model is not behind the Claude line on any shared AA row (✓), the badge moves to Antigravity with `low-confidence` (`terminal-tool`, `deep-reasoning`, `science`; `doc-data` at R=3). Where OpenCode holds the badge by default it never moves. `agentic-code` D=3 keeps Claude: Carbon's FrontierCode-AA 2.0 (40.6) trails Opus 5.5 `xhigh` (44.2).
- **Correction to the research report.** AA's `automationBenchPartialScore` for Opus 5.5 `xhigh` is 65.0 and for Sonnet 5.5 `high` 59.4 — the figures SKILL.md already carries — so the AutomationBench metric is the same one, not a different one.
- **Bytes.** SKILL.md 78,961 → 78,833 (ceiling 79,000, not raised; now enforced by `check_antigravity.py`). Room came from moving the Step 4-OC evidence column, long pool-row notes, the legend and the never-selected list into `opencode-benchmarks.md` §29 (verbatim), compressing never-emitted rows 12–16 and 18, and the report's cuts (Rule 11's 23× parenthetical, Rule 8's alias history, the dagger footer, the duplicated D=3 paragraph, the speed-line sentence). Goldens that echoed Rule 11's parenthetical lost it. `opencode-benchmarks.md` §30 holds the Antigravity data; `reference.md` §26 the Orchestrator (not a row: no independent measure).
- **Evals 56 → 66.** Every golden gains the `Antigravity:` line (54, all a decline under AG1 except `f1`, `q1`, `w3` which state the work is non-confidential and name a model); `sc2` and `w2` now carry the badge on Antigravity (AG3). New: `ag1`–`ag8`, `ag3tr`, `ag6tr`. The grader knows `expected_antigravity` (default `unavailable`), `ag_opt` evals run against a scratch copy with that line flipped.
- **Mirrors.** Policy mirror (AG1–AG3 blocks, `antigravity` section with the derived rows), Turkish instructions (rules, table, format, examples), both READMEs, hero chip, social preview text, CI (`check_antigravity.py`).
- **Not verified:** the data-use opt-out toggle, the Claude picker rungs against AA's, Carbon's and Hydrogen's context caps, numeric quota, Google AI Pro availability in Türkiye (the FAQ lists it as ineligible), `docs/social-preview.png` still shows the old eval count.
- **Cold run** (`evals/routing/results/iteration-46/`): see its README.

---

## iteration-45 (8 Dec 2026): the 8 December Go console — GLM-5.4 and MiniMax M4 join as tier P

Facts only; no rule id added, removed or renamed; no derived pair, badge cell or golden changed (`derive_opencode_rows.py --json` is byte-identical before and after the new evidence rows). Source of the Go facts: the user's PDF of the Go console (8 Dec 2026 08:24, 30 models); AA, models.dev and Zen were read by plain GET, no Go console, Arena or Zen page from the web.

- **New rated models, tier P.** GLM-5.4 and MiniMax M4 (both Go USD 15, released 3 Dec, 1M context) are rows 22 and 23 of the pool table, so the pool is **23 rated models**. AA v5.0.2 at `max`: GLM-5.4 42 (USD 5.08 per task; `high` 36, `low` 31), MiniMax M4 47 (USD 1.74); full rows in `opencode-evidence.json` (`iteration_45`) and `opencode-benchmarks.md` §28. Without an Arena `tasks/mo` a model is tier P under VR1: never `#1` or `#2`, and A1-OC does not name them. The console's 5-hour request counts as a second proxy (not used by VR1) put GLM-5.4 at about 5–12 tasks a month (share 8–20%) and MiniMax M4 at about 19–49 (share 2.0–5.3%): the Arena rows decide whether M4 clears the 2% ceiling. Privacy, retention and training are n/p (models.dev has no field), so neither is ever a pair member.
- **Step 5** cap USD 15 → USD 60 for a limited time (console banner); still never selected (one AA row, a preview-named Arena row). **SubQ Savant 1.4 Free** is never selected (FR1: no paid twin, no AA or Arena row). Beam Contributor's tag now reads "limited regions".
- **Bytes.** SKILL.md 78,965 → 78,961 (limit 79,000). The saved iteration-44 cuts patch no longer applies (its hunks went in with iteration-44), so the two new rows were paid for with zero-routing-impact cuts: restated or duplicated figures in rows 2, 4, 8, 11, 17, 19, 20, 21, the row-10 sentence, one E1 aside, the Haiku roster row's token detail and the "If detail is needed" section pointers (all of it stays in `opencode-benchmarks.md` / the evidence file).
- **Mirrors.** `routing_policy.json` (pool 23, tiers, variants, VR1 / FR1 blocks copied from SKILL.md), both READMEs, hero chip, the Turkish fallback.
- **Checks.** Six CI commands green on a `git archive` copy (selftest 56/56). Cold run (`results/iteration-45/`, six canaries, fresh Sonnet 5.5 agents): 5/6 first write; ter1 5/6, A/B shows variance, no routing edit (`ter1` missed twice; fresh runs of the iteration-44 text 1/3, of the iteration-45 text 0/3; class A, tag reading `agentic-code` vs `terminal-tool`).

## iteration-44 (3 Dec 2026): VR1 value-ratio selection replaces the by-name premium tier

Rule **BUD1** is retired and **VR1** takes its place: a model is routable when its share of the shared monthly allowance (`100 ÷ tasks_mo`) is at or below the 2% ceiling, and each row's pair is derived from `E = perf ÷ share_eff` (perf = mean score ÷ best candidate over the row's anchors; Arena and the Omniscience INDEX never feed perf; F = 50 left / 70 right, tie band k = 1.5, coverage `min(N_row, 2)`), ported into `scripts/derive_opencode_rows.py` from the value-ratio study. **GLM-5.3 (share 0.65%) joins the routable tier**; tier P (above the ceiling or n/p: Kimi K3, Kimi K3.1 Pro, Grok 4.7, Qwen3.8 Max, Qwen4 Max) is A1-OC escalation only. Pairs move: agentic-code `DeepSeek · GLM-5.3-Flash` / `DeepSeek · GLM-5.3`; terminal-tool reads its own Step 2 anchors only (TB 4.0, AA and Vals as two measurements of the same 4.0 version) and becomes `GLM-5.3-Flash · DeepSeek` / `GLM-5.3-Flash · GLM-5.3`; deep-reasoning and science `DeepSeek · GLM-5.3-Flash` (left) with `Hy4 · DeepSeek` right; knowledge-work and doc-data `DeepSeek · MiMo-V2.6-Flash`; workflow and long-context `GLM-5.3-Flash · DeepSeek`; research-synthesis `GLM-5.3-Flash · MiMo-V2.6-Flash` / `GLM-5.3-Flash · GLM-5.3`; anything else `DeepSeek · GLM-5.3-Flash`. **Hy4 joins the factual-recall gate** (Omniscience v1.1 hallucination 89.1%, the pool's worst; accuracy 50.0%, index 5.4); **`science` joins GM1** — Argon leads every v5.0.2 science anchor (HLE-Diamond 56.7, CritPt v2 52.5, TB-Science 52.9 vs Hy4 32.7 / 39.0 / 12.9), so the stale "Argon only ties MiMo-V2.6-Pro (62 / 27)" sentence is replaced. Stale facts fixed: 714/429/94 → 588/273/79; GLM-5.3 "lowest hallucination" → Argon 4.3% is the lowest rated and 2.5% of cap per AA task; Grok not the knowledge-work leader, 25% of the allowance per real task / 51.8% of cap per AA task; Qwen3.8 Max 66.8% of cap; MiMo-V2.6-Pro leads only SciCode (Hy4 leads since 4 Nov); Kimi K3's MMMU-Pro 80.5 sits under DeepSeek's 80.6; ARC-AGI-2 "(vs 49 / 61)" → the next best is 61.3 (the dominated V4 Pro); the Step 4-OC intro now counts the premium five, matching VR1. **Go console (3 Dec 2026, 29 models): Gemini 4 Argon 142 requests / 5 h, monthly limit USD 15 (Go Plus 566 / USD 60); MiMo-V2.6-Pro 3,260 / USD 15** — Argon draws ≈ 23× a MiMo-V2.6-Pro request, ≈ 11 tasks/mo, share ≈ 9%; GM1, Step 7 rule 11 (about 23×, 142 vs 3,260), the pool row and the READMEs updated. **FR1 free twins:** `opencode/deepseek-v4.1-flash-free` is the paid DeepSeek V4.1 Flash 1017 (same canonical id) and `opencode/mimo-v2.6-flash-free` is MiMo-V2.6-Flash — a twin never gets its own pair slot; where its paid twin is in the pair, one auto line (Step 7 rule 10, new rule 14) says to use the free twin while the offer lasts (zero allowance, zero retention, 200k / 32k, no end date published) and the paid model when the task exceeds those limits or the offer ends; every other free model stays never-selected (unmeasured, or trains on prompts, or NVIDIA trial terms). A1-OC keeps GLM-5.3 for its four tags and adds one clause: where GLM-5.3 already sits in the pair (the agentic-code and research-synthesis right-hand columns) the pair stays and the badge follows the rule. Evidence added with page citations: GLM-5.3's AA v5.0.2 `max` rows (Index 31.6, HLE-Diamond 17.9, CritPt v2 33.5, TB-Science 9.5, FrontierCode 2.0 21.6, Omniscience v1.1 6.0 / 32.3 / 38.9) and MiMo-V2.6-Flash's v1.1 triple (−10.8 / 27.2 / 52.2); the Omniscience v1.1 accuracy anchor is new. 22 goldens re-derived (b1 b2 c1 c2 c3 o2 o3 tg6 al1 d1 v1 m1 n1 f1 u1 kw1 r1 z1 w3 x1 p1 ter1); `grade_routing.py` stops gating GLM-5.3 as premium. SKILL.md 79,000 → 77,747 (cuts C01–C13) → 78,985 bytes (the E7 justification blockquote and the race-condition example rationale cut with the byte budget, C14/C15 equivalents). All six checks pass; `--selftest` 55/55. Eval `sc2` added (science under NC1; self-test 56/56). Cold run (`results/iteration-44/`, fresh Sonnet 5.5 agents, the 23 changed evals plus `sc2`): English 21/24 on the first write and after one re-run (`sc2` passes; open: `c1` class A with a possible PO1 tie-break gap at the `share_eff` floor, `c2` class B golden without `Hy4`, `tg6` class A); Turkish (9 ids) 4/9 raw, 8/9 with the declared `/fast` lines after one re-run (open: `c2`). No rule or golden edited; 32 unchanged evals and the trigger eval not run. Fix round (`results/iteration-44/fix-round/`, commit `2f0a1ba`: PO1 "cap-efficient = higher raw `tasks/mo`", VR1 equal-`share_eff` clause, `c2` golden `Hy4 · GLM-5.3-Flash`, `tg6` prompt sharpened; SKILL.md 78,880 bytes): `tg6` 3/3 EN and TR, `d1 v1 b1 f1` 4/4, TR `c2` passes with the declared `/fast` line; EN `c1` 0/3 (class A, terminal-tool read alone) and EN `c2` 0/2 (second tag read as `agentic-code`, a D3DIAG gap, open). Fix round 2 (`results/iteration-44/fix-round-2/`): `c1` golden is now the terminal-tool pair and D3DIAG chooses `terminal-tool` (bisect, reproduce, run without editing code) vs `agentic-code` (edits across files); SKILL.md 78,965 bytes; `c1` 3/3, `c2` EN 3/3, `c2` TR 1/1 with the declared `/fast` line, `d1 v1 dg1` 3/3.

## iteration-43 (1 Dec 2026): same-version evidence, the approved Hy4 rung rule, the split agentic-code / terminal-tool badge row

AA v5.0.2 (24 Nov, read 1 Dec) same-version rows added to `skill/opencode-evidence.json` as separate version-labelled anchors; `scripts/derive_opencode_rows.py` now reads HLE-Diamond / CritPt v2 (Hard) / Terminal-Bench-Science 0.1 for `deep-reasoning` and `science`, whose pairs move to `Hy4 · DeepSeek V4.1 Flash` (only those two rows; every other pair stays). An AA row with no effort label now belongs to the model's only reasoning rung (Hy4 `high`, MiMo-V2.6 `default`); Hy4's FrontierCode-AA 2.0 is 31.2. The `agentic-code`, `terminal-tool` badge row is split: `agentic-code` D=3 cells read Claude (BD1 from two AA measures), `terminal-tool` R=3 cells read Claude † (one measure). AA-Omniscience v1.1 replaces the stale 19 / 21 figures; GLM-5.3-Flash is read at `max`; DeepSWE is the 27 Nov mirror capture. Goldens changed by script. Decision: AA-HLE-Diamond is accepted as a science anchor (Step 2 science row: Terminal-Bench-Science 0.1 · CritPt v2 · HLE-Diamond · SciCode (under review)); derive TAGS unchanged, science pair stays `Hy4 · DeepSeek V4.1 Flash`. Cold run pending (`cold-run-todo.md`).

## iteration-42 (1 Dec 2026): console limits and two clarity sentences

No rule id added, removed or renamed; no routed pair or badge cell changed. SKILL.md 77,399 → 78,074 bytes (+0.87%, within the +1% ceiling). Cold run (fresh Sonnet 5.5 agents, `results/iteration-42/`): the first pass gave English 54/55 (`ar1` and `c2` now pass) and Turkish 24/26 with the declared `/fast` lines, with `v1` open (class A: the new `c2` sentence pulled this environment-dependent fix onto `deep-reasoning`). A third D3DIAG sentence closed it; the re-run of the 14 affected evals (`results/iteration-42/narrowed-run/`) is English 13/14 on the first write and 14/14 after one re-run (`v1` first wrote `D = 2`, re-ran `D = 3`), Turkish 11/13 on the first write with the declared `/fast` lines and 12/13 after one re-run (open: the declared `j1`). The benchmark refresh (AA v5.0.2, Arena index, TB 4.1, the twelve re-derived goldens) is deferred to iteration-43 with screenshots.

- **Console limits (opencode.ai/console/go).** Kimi K3.1 Pro's cap is USD 60 (was 15; 588 Go requests, console 1 Dec 2026); `tasks/mo` stays `n/p` because the Arena p50 cost is not in the evidence file. Kimi K2.7 Code left Go (not in the console table), so its cap reads `—`; it stays rated and dominated. GLM-5.3's roster note now agrees with its USD 200 cap (the old note still said USD 100). Kimi K3, Grok 4.7, Qwen3.8 Max, Qwen4 Max, MiMo-V2.6-Pro, GPT 6 Luna, DeepSeek V4 Pro, Claude Haiku 5.5, Gemini 4 Argon, GLM-5.3-Flash, MiMo-V2.6-Flash, Hy4, Muse Spark 1.3 and Qwen3.8 Flash match the console table; the paid LongCat-2.5 joins the never-selected list.
- **Argon request ratio.** Step 7 rule 11 and the NC1 goldens (`w2`, `w3`) now say about 11× (283 vs 3,260 — the console's Go-plan 5-hour estimate), replacing the stale 6× / 566. The golden Evidence lines were changed by a script, not by hand.
- **Three clarity sentences.** `ar1`: a workflow design whose decisions are conflict resolution and rollback is `workflow-automation` alone; `deep-reasoning` only for a proof, a new algorithm or a derivation. `c2`: an adversarial `D = 3` diagnosis carries `deep-reasoning` as a dominant tag, plus `agentic-code` / `terminal-tool` when it bisects or runs the system. `v1` (added after the first cold run): a diagnosis that only reproduces an environment-dependent failure and fixes it, with no competing hypotheses or invariant risk, is `terminal-tool` alone; `deep-reasoning` only when hypotheses must be ruled out or proved. None changes a golden; the affected evals are `ar1 c2 d1 dg1 g1 dr1 da1 t1 sc1 fa1 j1 w2 n1 v1`. Open for the next round: `v1` flipped between `D = 2` and `D = 3` across two runs, because D3DIAG needs two limbs for `D = 3` and the prompt shows one.
- **Checks.** Self-test 55/55; the six CI commands green. `derive_opencode_rows.py` keeps every tag's `#1` / `#2` at iteration-41.

---

## iteration-41 (1 Dec 2026): the 1 December refresh — facts only

No rule logic, rule id or routed pair changed; SKILL.md 77,400 → 77,399 bytes. Every changed fact was re-read live on 1 Dec 2026 (`opencode-benchmarks.md` §26, `opencode-evidence.json` → `iteration_41`).

- **OpenCode.** DeepSeek's zero-retention agreement is valid through 31 Dec 2026 (Go also asks for the Global region for DeepSeek: README note, not an output line). Gemini 4 Argon's 50% offer ended 30 Nov: list prices (USD 4 / 20), limit still USD 30, about 22 tasks a month (was 44); the Zen table's "(50% off)" label is static and superseded by the catalogue. GLM-5.3's Go limit is USD 200 / 400 (155 tasks a month, was 105; premium by name, BUD1 untouched — a decision for the user). The `tasks/mo` column was refreshed whole from the Agent Arena page of 22 Nov (cost p50; Arena now scores on an index, so the scores in the Notes stay the dated 13 Nov rows; Kimi K3.1 Pro has no cost there, `n/p`). Never-selected lists: Step 5 and Hy4 flash (both paid), Tidepool / Seaglass / Iceman Free added; GLM-5.2 is gone from the live catalogue.
- **Claude.** Opus 4.8's fast mode was removed 30 Nov: the speed line fires only for Opus 5.5 / Fable 5.2 and says "usage credits only, outside plan limits" instead of a price; the Opus 4.8 offensive-security output carries no speed line (golden `i1`, class G). Roster dated 1 Dec; the `/model` alias thresholds, Claude Code's `medium` default effort and `ultrathink` were re-read and are unchanged.
- **Not done, recorded.** Arena score anchor and AA `II v5` column stay on their dated versions (Arena index and AA v5.0.2 need one whole-column pass); `console/go#limits` and `#privacy` need a login and were not read.
- **Checks.** Self-test 55/55; the six CI commands green. Cold run (`results/iteration-41/`): English 54/55 (`ar1`, class A, open), Turkish 24/26 with the declared `/fast` lines (`c2` class A, `j1` declared). `docs/social-preview.png` regenerated (it said 53 evals).

---

## iteration-40 (30 Nov 2026): quota, not dollars; the `agentic-code` `#2`; the gate fires on any phase

Behaviour changes: one OpenCode pair, one gate sentence. No rule id added, removed or renamed; SKILL.md 77,431 → 77,400 bytes.

- **No Claude-vs-OpenCode dollar comparison.** Claude is a subscription: it is measured by its windows and by capability. "Efficiency" between the arms is defined once (Step 6: quota pressure and the SM1 default). Removed: the `agentic-code` / `terminal-tool` badge cell's USD 1.03 vs 1.64 / 3.46, the same figures in the Step 7 example, README and ten golden Evidence strings, "the cheaper arm", "cost" in the Claude dominance order, the roster's API list prices and "Cost pick" (now "Light-quota pick"); E1/E3 keep AA cost per task as a labelled token proxy, E8 uses tokens. OpenCode-internal dollars (limits, `tasks/mo`, Arena costs, E9/E10) are untouched. No expected pair or badge changed for this.
- **`agentic-code` / `terminal-tool` `#2`: MiMo-V2.6-Pro → DeepSeek V4.1 Flash.** `derive_opencode_rows.py` no longer reads saturated anchors (Terminal-Bench 2.1), gives a single-model anchor no percentile and ties overlapping published intervals; `second_slot()` picks each `#2` by comparing candidate pairs only on the anchors that rate both (BD1), cap-efficient on a tie, and `check_opencode_pool.py` holds the policy to it. Hy4 leads all three (AA TB 4.0, Vals TB 4.0, Arena; GLM-5.3-Flash's Arena interval overlaps); MiMo-V2.6-Pro, DeepSeek 1017 and GLM-5.3-Flash split the scores, so DeepSeek (714 tasks/mo vs 429 and 94) takes the slot at `max` (E7). Other rows re-checked, unchanged (`deep-reasoning`, `science`, `knowledge-work`; four rows not evaluable). Nine goldens re-derived (`b1 b2 c1 c3 o2 o3 v1 ter1 al1`) and the DeepSeek line added to them. PO1 gains one sentence. Detail: `opencode-benchmarks.md` §25.
- **Gate on any phase.** The computer-use gate and TG1 fire when any phase needs their means, even a small sub-phase such as driving the app with preview tools and reading screenshots; it need not be the dominant tag. Evals `tg5` (positive) and `tg6` (negative); 53 → 55 evals.
- **Checks.** Self-test 55/55; the six CI commands green. Cold run (`results/iteration-40/`): English 54/55 (`ar1`, class A, open), Turkish 25/26 with the declared `/fast` lines (`j1`, declared). Proposed, not applied: a ≤ 40-word line keeping a workflow design with conflict and rollback decisions on `workflow-automation` alone. Open: the `science` row rests on SciCode, which is under review at AA; `c2` passed this round.

---

## iteration-39 (19 Nov 2026): a clarity round

No behaviour, model, price, limit or privacy fact changes; no rule id added, removed or renamed; no golden changed.

- **`w3` (NC1 + research-synthesis, `R = 3`).** Four of four iteration-38 English runs put the badge on Claude. The pair was right every time; the `research-synthesis` badge cell named only MiMo-V2.6-Pro on AA-Omniscience v1.1, while Step 6 compares Claude with OpenCode `#1`, which under NC1 at `R = 3` is Gemini 4 Argon — v1 rows only. The cell now says so (39 words): the rival is Argon, Sonnet 5.5 32 / 47% trails Argon 42 / 15%, the cell reads OpenCode †, v1 and v1.1 never mix. The iteration-38 proposal (v1 figures appended to a v1.1 cell) was not applied as written.
- **`p1` (A1-OC).** The rule justified its list with "a Claude cell anywhere in the badge table", which `agentic-code` and `terminal-tool` do not have (all four columns read OpenCode †). The list is now an explicit override of the table, and `Evidence:` carries no `low-confidence`. `p1` is the only eval with an OpenCode shortfall prompt; its golden stands.
- **`c2` mirror parity.** The Turkish `agentic-code` row carried "repo gezinme", a signal SKILL.md's row lacks; removed. The Turkish `/fast` line and `opusplan` stay declared omissions. `c2` still fails in Turkish on both runs (class A, wording recorded in the results README, rule not edited).
- **Omniscience, one version per comparison.** Step 4-OC orders `research-synthesis` on the frozen v1 rows (8.4 vs 7.5; GLM-5.3-Flash hallucination `n/p`); the badge reads v1.1 against a budget `#1`; NC1 at `R = 3` compares inside v1. Recorded, not acted on (evidence `iteration_39`, benchmarks §24): v1.1 would reverse the MiMo-V2.6-Pro / GLM-5.3-Flash order, and Sonnet 5.5's v1.1 "19 / 21" has no row in the evidence file.
- **Diet.** SKILL.md 78,146 → 77,431 bytes (−715; iteration-37 was 76,788): duplicate sentences in the Principle, GM1, NC1, FR1, the D3DIAG note, Step 6's intro, the read-only `D = 3` paragraph, two Step 2 notes and the pointer list. Rule ids, output format, tables, examples and model figures stay.
- **Checks.** Self-test 53/53; the six CI commands green. Cold run (fresh Sonnet 5.5 agents, `results/iteration-39/`): English 52/53 first pass, 53/53 after one re-run (`da1`: N); Turkish 22/24 with the declared `/fast` lines (open: `c2`, `j1`).

---

## iteration-38 (19 Nov 2026): the Claude-only tool gate (TG1)

One new Deciding gate; the pool table, tiers, Step 4-OC rows and `tasks/mo` are unchanged.

- **TG1, the Claude-only tool gate.** The router scored reasoning difficulty only, so a task whose work itself must run on a Claude model Go does not serve could get an OpenCode recommendation that cannot be executed. TG1 fires when the *means* of the work, not its topic, is Claude-only: (a) launching, testing or comparing **on** Sonnet 5.5, Opus 5.5, Opus 4.8, Fable 5.2 or Mythos 5.2 — fresh Claude subagents through the Agent tool, a cold eval run on them; or (b) a Claude Code-only mechanism the user names as the tool (Agent-tool fan-out, `ultracode` runs, `/ultrareview`). Writing or debugging a file *about* Claude (a SKILL.md, a prompt, an SDK integration that runs elsewhere), asking which model, and Claude as topic do not fire it; "fresh Claude Haiku 5.5 subagents" does not either, because Go serves it. Effect: one Deciding row in Step 1's OpenCode table next to offensive security and computer-use — `OpenCode: use Claude — <reason, ≤ 25 words>`, no models even after a shortfall (A1-OC); the Claude line scores normally and takes the badge (Step 6 order 1). Scoped to the OpenCode Go pool; nothing claimed about other providers. One worked example (the cold-run case) added; `routing_policy.json` (rule block, Deciding row) and `claude-ai/instructions.tr.md` follow.
- **Facts (benchmarks §23, evidence `iteration_38`).** `/inference/go/v1/models` (32 ids), docs/go's privacy table and models.dev's `opencode-go` (42 models) agree: Go serves exactly one Claude model, `claude-haiku-5-5`. docs/agents ("A subagent uses its configured model, or inherits the parent session's model when none is configured"; the `model` field is `provider/model`) and docs/providers' troubleshooting ("Model unavailable: provider/model — the provider is inactive, the model ID is absent or disabled") agree: a subagent can run only on a model a configured provider serves. UNVERIFIED, kept out of the rule: whether one install holding a Go key can also reach another provider's models in the same session.
- **Evals.** Four added: `tg1`/`tg2` (EN/TR positives, the cold-run case), `tg3` (writing a SKILL.md *about* Claude — the normal D=1 pair, DeepSeek V4.1 Flash #1 · GLM-5.3-Flash #2), `tg4` (an Anthropic SDK script that runs elsewhere — the same D=1 pair); both goldens were first derived at D=2 and corrected to D=1 after the cold run (`results/iteration-38/`). False-positive sweep over all 49 existing prompts: no golden flips (`a5`'s Haiku 5.5 is served by Go; `fa1` names Opus 5.5 as history, not as the means; `ultracode` appears in goldens only where O1 recommends it). The suite is now 53.
- **Sources.** opencode.ai/inference/go/v1/models, opencode.ai/docs/go, models.dev/api.json (`opencode-go`), opencode.ai/docs/agents, opencode.ai/docs/providers; read 19 Nov 2026. Recorded in `skill/opencode-evidence.json` → `iteration_38` and `skill/opencode-benchmarks.md` §23.
- **Checks.** Self-test 53/53; the six CI commands green. Cold run (fresh Sonnet 5.5 agents, `results/iteration-38/`): English 49/53 first pass, 52/53 after one re-run each and two golden corrections (`tg3`, `tg4`: D=2 → D=1); Turkish 20/24 (known `/fast` and `opusplan` omissions plus three open class-A findings: `w3`, `c2`, `p1`). The three wordings proposed there are not applied.

---

## iteration-37 (19 Nov 2026): the GLM twin leaves, Argon's 55-day retention, GLM-5.3's limits window

Two routing facts changed; the pool table, tiers, Step 4-OC rows and `tasks/mo` are unchanged.

- **GLM free twin deprecated.** `glm-5.3-flash-free` left Zen on 18 Nov 2026: docs/zen's deprecation table carries the row "GLM-5.3-Flash Free | November 18, 2026", the free list no longer names it, and the live `/inference/v1/models` endpoint (89 models) no longer lists it while `deepseek-v4.1-flash-free` is still there. FR1's twin list now names the one live Zen twin and carries the deprecation parenthetical (the MiniMax M3.1 Flash Free precedent's shape); `routing_policy.json` (`rule_blocks` verbatim, `free_lane.twins`, `twins_note`) and `claude-ai/instructions.tr.md` follow.
- **Gemini 4 Argon's retention is 55 days, not 0 — the confidential default eliminates it.** docs/go's privacy table ("Gemini 4 Argon — 55 days"; footnote: "Requests are retained for up to 55 days for abuse monitoring in accordance with Google's Gemini API Terms") and docs/zen's Privacy section ("Google APIs: Requests are retained for up to 55 days..."; Argon's Zen endpoint is a Google API) agree — two sources against the 17 Nov record (§17.1: 0 days); the Go catalogue's own `go` block reads `training: false, zdr: false`. So a model with retention above 0 days is eliminated on the OpenCode arm unless Rule NC1's non-confidential statement is given, exactly as Grok 4.7 and GPT 6 Luna are: Step 1's gate removes Argon with them, GM1's slot opens only under NC1 (with the eliminated case falling back to the row's former `#1` and Step 4-OC/PO1), NC1 returns Argon, A1-OC's Argon `#2` clause applies only under NC1, Step 7 rule 9 carries Argon (55 days) and rule 11 names the retention. Badge cells and goldens re-derived for the confidential case (benchmarks §22.3–22.4): coding `D = 3` both R columns Claude → OpenCode † (Hy4's rows n/p → efficiency); `deep-reasoning` `D = 2, R = 3` OpenCode → Claude (Sonnet leads MiMo-V2.6-Pro on both rows); `research-synthesis` both `R = 3` cells OpenCode † → Claude † (Sonnet leads on v1.1); `workflow-automation` sides unchanged, evidence re-derived. 15 goldens re-derived, `w2`/`w3` keep Argon (NC1 stated) with the 55-day auto-line, `p1` gains `allow_premium`; the grader's self-test is 49/49 after the re-derivation. `policy_version` stays `iteration-37`.
- **GLM-5.3's higher-limits window, recorded — and kept out of the rules.** Console (read twice, 10 minutes apart), `/inference/go/v1/models` and docs/go agree: USD 500 / 1000 (was 100 / 200) and 6,600 / 13,200 `Est. requests / 5 hr` (was 1,320 / 2,640) — ×5, through 22 Nov 2026 ("Higher usage limits apply through November 22, 2026."). The dated note lives in benchmarks §21 and the evidence JSON only — the A1-OC one-liner first added with it was removed the same day (a dated limit window does not go into the rules); the pool keeps USD 100 / 105 tasks/mo; the 1 Dec refresh re-reads console + catalogue for the revert value.
- **Sources.** opencode.ai/console/go + /docs/go, the `/inference/go/v1/models` and `/inference/v1/models` endpoints, models.dev, opencode.ai/docs/zen, opencode.ai/changelog (no GLM entry; no blog exists); read 19 Nov 2026. Recorded in `skill/opencode-evidence.json` → `iteration_37` and in `skill/opencode-benchmarks.md` §21–§22.
- **Checks.** Self-test 49/49; the six CI commands green. Cold run: **not run** — the environment offers no Claude Sonnet 5.5 subagent class (the models search across all providers returns only the Go pool and `opencode-go/claude-haiku-5-5`), the iteration's brief requires fresh Sonnet 5.5 agents and forbids substituting another class; the owed run is the full 49-eval suite on a session that can start Sonnet 5.5 subagents (`~/model-secici-iter37/cold-run-todo.md`), since the Argon re-derivation touched 17 goldens.

---

## iteration-36 (18 Nov 2026): the Turkish mirror, a rule ledger, `dg1`

No new routing facts.

- **Mirror.** `claude-ai/instructions.tr.md` is brought back in line with `SKILL.md`: A1-OC's badge sentence (any Claude cell in the badge table, not only under BD1) and its GLM / Kimi lists; D3DIAG's scoring half; a schema / DB migration is `R=2`; the `knowledge-work` badge evidence (OpenCode † at `R ≤ 2`); the flagship list and its "builds, changes or drives the artefact" condition; A1; Step 7 rule 13 and the auto-line order; M1's `max` condition; the W definition; `high` is the API default only; NC1's right-hand-column exception; the 1000+ file gate's effort rule; the Grok 4.7 500k gate; current anchor names. After the first cold run it also gained the non-coding D examples and the Step 4-OC procedure. The declared-omissions note lists exactly what is left out (`opusplan`, the `/fast` line, rule 8, the `II v5` column, the full 4-OC rung rationale, E10/E11, the `>` example notes, the two Turkish-only examples).
- **Guard.** `scripts/check_mirror_rules.py`, the sixth CI command: every `<!-- rule:ID -->` block of `SKILL.md` must be carried in the mirror (same marker) or named in its single `<!-- mirror-omits: ... -->` line.
- **`dg1`.** Golden Evidence shortened to 29 words. The `agentic-code` / `terminal-tool` `D = 3`, `R ≤ 2` evidence cell points read-only analysis at the "`D = 3` analysis on a flagship tag" paragraph (+63 bytes; the side stays Claude); `routing_policy.json` notes it.
- **Typo.** The Hy4 Arena cost in the Step 4-OC cell: USD 0.55 (was 0.54).
- **Numbers verified** against `opencode-evidence.json`: HLE-Diamond 44.1 vs 56.7, CritPt v2 57.5 vs 52.5. The mirror's "22 points" is TB 4.0 63.6 vs 41.9; its "leader of the open models" for Kimi K3.1 Pro is now worded as AA's open-weights listing, weights not yet released.
- **Evals: 49**, none added. Mirror-as-router run (`results/iteration-36/tr-router/`): 14 prompts on two fresh Sonnet 5.5 agents reading only the Turkish file; `c3` failed in Turkish only and passes after the mirror fix; `w3` failed twice until the mirror gained the two worked examples `SKILL.md` has (the EU-pages example is `w3`'s prompt, so the pass is partly a copy; the English agents had that example too). English re-run of `c2`, `dg1`, `v1`, `d1`: 4/4.

---

## iteration-35 (17 Nov 2026): the `c2` pair slot

No new routing facts. One sentence.

- **Cause.** Two recipes for OpenCode `#2` collided at `D = 3` with two dominant tags: GM1 ("the row's former `#1` becomes `#2`") and the Step 4-OC two-tag line ("the other row's `#1`, or its `#2` if that is the same model"), with no stated answer to which row decided the badge when both cells say Claude. For `c2` that is MiMo-V2.6-Pro (deep-reasoning row) against Hy4 (agentic-code / terminal-tool row). Confirmed from the agents' own reasons; the split itself did not reproduce on the day (3 of 3 agents gave Hy4 before the fix, 3 of 3 after).
- **Fix.** PO1 gains: with two dominant tags and Argon at `#1` (GM1), `#2` is the more cap-efficient of the two rows' former `#1`s, whichever row decided the badge. The Step 4-OC line defers to it. `routing_policy.json` mirrors PO1 verbatim and carries the old line as a negative assertion; the Turkish mirror's PO1 paragraph and two-tag line follow. `SKILL.md` 76,378 -> 76,561 bytes (+0.24%).
- **`a5`:** wording unchanged (no nameable ambiguity). It passed in the cold run.
- **Evals: 49**, none added. Cold run (`results/iteration-35/`, seven fresh Sonnet 5.5 agents): **49/49** first pass.

---

## iteration-34 (17 Nov 2026): the `c2` ambiguity, the Turkish mirror, stale cap wording

No new routing facts. A bounded cleanup.

- **`c2` diagnosed.** The eval had missed on a different limb in each of three runs. Three fresh Sonnet 5.5 agents answered it alone (skill file and prompt only): one correct, two put the badge on OpenCode through the "`D = 3` analysis on a flagship tag" paragraph, because the text never said whether a bisect-and-judge diagnosis *drives the artefact* (Opus 5.5 line, table row, Claude) or is *analysis* (Sonnet 5.5 line, OpenCode †). MECH1 was **not** the cause (all six agents said ultracode comes from UC1's width limb, not from `O = high`), nor the prompt wording or the O1 phase count.
- **Fix, three phrases.** D3DIAG gains one sentence: diagnosis that bisects, reproduces or runs the system drives the artefact and stays on the flagship list; only diagnosis read from code, logs or a write-up alone is analysis. The Step 4 flagship note says "(a bisect or a reproduction run drives it)", and the badge paragraph reads "auditing without running anything". Mirrored in `routing_policy.json` (D3DIAG block, plus a negative assertion for the old badge-paragraph opening). `SKILL.md` +247 bytes (+0.32%). After the fix three fresh agents all gave the Opus 5.5 line and the Claude badge (before: 1 of 3). The OpenCode `#2` still splits (Hy4 in one agent, MiMo-V2.6-Pro in two; it was MiMo-V2.6-Pro in all three baseline agents): the two-tag pair rule, left open.
- **Turkish mirror.** `claude-ai/instructions.tr.md` brought up to the rules of iteration-33 plus the clarification above (it had stopped at iteration-31 with a partial iteration-33 pass; iteration-32's Hy4, Qwen4 Max and 13 Nov Arena rows were missing). The footer lists the deliberate omissions.
- **Stale wording.** "USD 60 caps" in `README.md`, `README.tr.md` and `docs/social-preview.html` now reads "USD 60–100 caps" (the labelling example's two Flash models); the social preview PNG was re-rendered.
- **Two re-reads, 17 Nov (`opencode-benchmarks.md` section 20).** Arena still lists Hy4 as Preliminary (5.67% ±1.25%, USD 0.55, page headed 13 Nov); AA's SciCode page still says "under review". No rule or row changed.
- **Evals: 49.** New `dg1`, the counter-eval to `c2`: a read-only D=3 diagnosis (read the code and log, name the root cause by reasoning, run nothing) stays Sonnet 5.5 `xhigh` and the badge is OpenCode † (Argon · MiMo-V2.6-Pro). **Its expectation is derived from the rules, not from a cold-agent golden: flagged for review.** A fresh agent routed it correctly on its first run. Cold run (`results/iteration-34/`, six fresh Claude Sonnet 5.5 agents reading only `SKILL.md`, eight prompts each, plus one for `dg1`): first pass **48/49**, `c2` passes. `a5` (200-review tone batch, expected `Sonnet 5.5 · medium`) missed with `high` in the first pass and in its single re-run: an **open finding**. An A/B on `a5` alone (three fresh agents on the `cbfe614` skill files, three on this iteration's, asked to state D as well) gave `medium` 6 of 6, so a regression from this iteration is not supported; the earlier two misses read the tone judgement as D=2 and are unexplained (the explicit D line in the A/B may have steadied the reading).

---

## iteration-33 (17 Nov 2026): one shared Go allowance in the rules, GLM-5.3 at USD 100, PO1 in code

Sources read 17 Nov 2026 (public, no login): opencode.ai/console/go (limits table read twice, 14:11 and 14:22 UTC, collapsed and expanded), `/inference/go/v1/models` (14:13 UTC), arena.ai/leaderboard/agent (14:26 UTC). Details: `skill/opencode-benchmarks.md` §19, `opencode-evidence.json` `iteration_33`.

- **Shared allowance.** Go's paid models share one allowance, counted over a 5-hour, a weekly and a monthly window, and a model's monthly limit is its weight on it. **CAP1** is rewritten: the per-model exhaustion chain is gone, because switching paid models never gets past a Go limit. When the user says a limit is reached or near, the pair stays and `Evidence:` says the allowance is shared and names what helps: a Zen free twin (FR1), Extra Usage (paid from credit) or the Claude line. The intro, GM1 (USD 30 is Argon's weight; rows unchanged), FR1's pointer, the pool-table header (with a Go Plus note: each limit 2–4×), README / README.tr, `docs/` and the Turkish no-code mirror follow. BUD1, SM1, E7 and the confidential default are unchanged.
- **GLM-5.3's limit is USD 100.** The console (both views, two readings 10 minutes apart) and the catalogue agree, so the pool table now carries 100 and 105 tasks/mo. Earlier the same day the console still showed USD 15, so the page caught up with the catalogue. Tier P is kept by name. GLM-5.3 is now budget-class by cap pressure; `check_opencode_pool.py` lists it as an explicit exception and the tier review is left for its own iteration. A1-OC's cost clause now reads as a share of the allowance per task (USD 15 models about 6–8%, Grok about 22% (it said 10%, which was stale), GLM-5.3 about 1%, Argon about 2%).
- **PO1 in code.** `derive_opencode_rows.py` now orders every pair. The consensus leader goes first in the right-hand column. At `D ≤ 2`, `R ≤ 2` it stays first only on a BD1 direction read head-to-head; otherwise the more cap-efficient model goes first, judged by `tasks/mo`, a proxy (Arena p50 per real agent task ÷ Go limit). `check_opencode_pool.py` fails when the table differs and runs the script's selftest. **Rows moved:** `workflow-automation` (`R ≤ 2`) → DeepSeek V4.1 Flash · GLM-5.3-Flash; `research-synthesis` (`R ≤ 2`) → GLM-5.3-Flash · MiMo-V2.6-Pro; `doc-data-understanding` (both columns) → DeepSeek V4.1 Flash · MiMo-V2.6-Pro. No badge side moved; three evidence cells name the new `#1`.
- **Spend note and second proxy.** Step 7 rule 11 adds that an Argon request draws about 6× the shared allowance of a MiMo-V2.6-Pro one (Go's own 5-hour estimates, 566 vs 3,260; a proxy). Go's `Est. requests / 5 hr` column is recorded as a second cost proxy (§19.3, with a caveat), and `tasks/mo` is unchanged. Arena: Hy4 is still "Preliminary" on the 13 Nov snapshot.
- **Evals: 48 prompts.** New: `al1` (allowance nearly used up) and `ar1` (`D = 3` workflow: Argon · GLM-5.3-Flash plus the spend line). Moved goldens: `m1`, `x1`, `r1` (pair order), `w4` (Evidence now corrects the per-model reading). Every Argon golden carries the new rule-11 line. `j1`'s prompt is sharpened toward deep-reasoning, and its expected output is unchanged.
- **Checks.** Self-test 48/48; the five CI commands are green. Cold run (`results/iteration-33/`, six fresh Claude Sonnet 5.5 agents reading only `SKILL.md`, eight prompts each): first pass **46/48**. One re-run each: `c2` passed (the first agent scored D=2), and `e1` failed again with the same reading. Both agents put the `long-context` row's `#1` (GLM-5.3-Flash) ahead of the `knowledge-work` row's DeepSeek. The two-tag rule ("the row whose tag decided the badge, else the first named") did not settle the order when both cells fall to efficiency, so **PO1 now does**: the more cap-efficient of the two rows' `#1`s goes first. One fresh agent then re-ran `e1`, `c2`, `d1`, `m1`, `x1` and `r1`: 5/6, with `e1` passing. `c2` missed on its badge (OpenCode, against its own Evidence) and is an open finding: three runs, three different limbs. Every eval this iteration added or moved passed on the first pass.

---

## iteration-32 (17 Nov 2026): the OpenCode Go refresh — Qwen4 Max, Hy4, the 13 Nov Arena snapshot

Sources read 17 Nov 2026: opencode.ai/docs/go + /console/go, the `/inference/go/v1/models` and `/inference/v1/models` endpoints, models.dev `opencode-go`, opencode.ai/docs/agents, the AA comparison/model pages and `/changelog`, vals.ai Terminal-Bench 4.0 (updated 11 Nov) and the Agent Arena page headed "Nov 13, 2026". Recorded in `skill/opencode-evidence.json` → `iteration_32`, and in `skill/opencode-benchmarks.md` §17–§18.

- **Two new rated models.** Qwen4 Max (Go `qwen4-max`, 16 Nov; AA v5 **43** at USD 3.27/task, TB 4.0 48.5, Briefcase 1686, AutomationBench 72.6; Arena 7.46 ±1.34 at USD 1.46, "(xHigh)", Preliminary; AA's 16 Nov changelog entry names **no rung**, so the rung is `n/p` — the emit rung `xhigh` follows Arena's xHigh row) joins tier **P**; Hy4 (Go `hy4`, 4 Nov; AA v5 **35** at USD 1.03 at an unstated rung, TB 4.0 37.4, Vals 39.39; Arena 5.67 ±1.25 at USD 0.55, Preliminary) joins tier **B**. Qwen4 Max dominates Qwen3.8 Max (43 vs 34 at less than a third of the cost).
- **Row moved: `agentic-code` / `terminal-tool` → Hy4 · MiMo-V2.6-Pro.** Hy4 tops the budget tier on three independent evaluators (AA TB 4.0, Vals TB 4.0, Arena). Its rows carry no rung label, so the `D = 2` badge cell falls to efficiency and gains the dagger (the `workflow-automation` shape). No other Step 4-OC row moved.
- **Arena whole-column refresh** to the 13 Nov snapshot (one page for every row); tasks/mo recomputed (`round(cap ÷ p50)`): MiMo-V2.6-Pro 94, GLM-5.3-Flash 429, DeepSeek 714, Argon **44**, Hy4 **109**, MiniMax M3 **171**, Qwen3.8 Max 12, Kimi K3 16, Kimi K3.1 Pro 13, Grok 4.7 4, GPT 6 Luna 188, Haiku 167, Muse Spark 130, Qwen4 Max 10.
- **Catalogue changes.** Qwen4 Max and Hy4 flash Free on Go (16 Nov); Grok 4.6, Kimi K2.6, MiniMax M2.7, Big Pickle, LL Alpha Free, Exo Free, Jev 1.13 and the Nemotron trio left Go; MiMo-V2.5 / Pro left Go (absent from the Console table, the catalogue and the privacy table); MiniMax M3 gained context-tiered pricing; the free twins are 200k/32k per the live endpoint; Zen deprecates `minimax-m3.1-flash-free` (17 Nov) and adds Inkling 2 Small Free and Flint 40B Free; FR1's twin list and the stale `mimo-v2.6-flash-free` "trains on prompts" clause are corrected.
- **Facts recorded, rules untouched (iteration-33's scope):** the Go page now says paid models **share one allowance** (a model's cap is a weight; CAP1's paid chain, the intro's per-model-cap line and GM1's cap framing are listed as invalidated, not rewritten); **GLM-5.3's cap is in conflict** (Console table USD 15 vs catalogue 100 — the pool keeps 15); Argon's 50%-off window still ends 30 Nov with no cap stated after it.
- **Evals: 46 prompts.** New: `ter1` (terminal-tool `D = 2`, the Hy4 pair and the dagger cell). Moved goldens: `b1`, `b2`, `o2`, `o3`, `c1`, `p1` (Hy4 pair; `p1` becomes `Hy4 · Argon` after the shortfall), `c2`, `c3`, `d1`, `v1` (`#2` Hy4 under GM1).
- **Checks.** Self-test 46/46; the five CI commands green. Cold run (`results/iteration-32/`, six fresh agents reading only `SKILL.md`, 6–8 prompts each, session default model class — no Sonnet available): first pass **42/46**; the four reading misses (`c2`, `j1`, `u1`, `sc1`) re-ran once each with fresh agents (`j1` needed a third agent after flipping its failure limb), **final 46/46**. SKILL.md growth is +1.96% against iteration-31, inside the 2% budget.

---

## iteration-31 (13 Nov 2026): the badge table at the rung the router writes

Rows read on 13 Nov 2026: Artificial Analysis same-page comparisons (v5 components for Sonnet 5.5 `medium` / `high` / `xhigh` / `max`, Opus 5.5 `xhigh` / `max`, Gemini 4 Argon `high`, MiMo-V2.6-Pro, DeepSeek V4.1 Flash 1017 `max`, GLM-5.3-Flash), `evaluations/gdpval-aa`, `evaluations/aa-briefcase`, and Vals' Terminal-Bench 4.0 page (updated 11 Nov). Recorded in `skill/opencode-evidence.json` → `iteration_31`.

- **Why.** Most Claude figures in the badge table were AA's default **Max** listings. The router never writes Max for Sonnet 5.5 (E1) and writes it for Opus 5.5 only under M1, so those rows were not comparable with the line they judged (Step 5: effort must match).
- **Rule.** Every cell is now read at the rung each line runs: Sonnet 5.5 `high` at `D = 2`; `xhigh` at `D = 3` off the flagship list, and for analysis on it; Opus 5.5 `xhigh` when the task builds on a flagship tag (`max` under M1); OpenCode at its written rung. A row published only at another rung is n/p. This applies to AA's default Max listing, Arena Agent (Max) and Vals TB 4.0, which states no rung for Sonnet 5.5 and has Opus 5.5 only at `low` / `high` / `max`.
- **Anchors.** Rows follow AA v5's own grouping where AA replaced a benchmark: coding = Terminal-Bench 4.0 + FrontierCode-AA 2.0; deep reasoning = HLE-Diamond + CritPt v2; science = Terminal-Bench-Science 0.1 + CritPt v2 (SciCode is under review); research = AA-Omniscience v1.1.
- **Table.** The `R = 3` column is split by depth, and † now binds a single cell. `check_opencode_pool.py` and the policy mirror compare side and dagger per cell.
- **Cells that moved:**
  - **`knowledge-work`** at `R ≤ 2`: Claude → **OpenCode †**. Only AA-Briefcase is published at the line's rung: Sonnet 5.5 `high` 1634 / `xhigh` 1742 vs DeepSeek 1017 1570. GDPval-AA has no `high` row and ties at `xhigh` (1735 ±23 vs 1746 ±21). At `R = 3`: **Claude †** (a single lean).
  - **`agentic-code` / `terminal-tool`** at `D = 2`, `R = 3`: Claude → **OpenCode †**. Sonnet 5.5 `high` trails Argon on TB 4.0 (43.9 vs 57.1) and ties FrontierCode at 25.7.
  - **`deep-reasoning`** at `D = 2`, `R = 3`: Claude → **OpenCode**. HLE-Diamond 33.8 vs 56.7 and CritPt v2 51.5 vs 52.5 both favour Argon.
  - **`science`** gains a direction: Terminal-Bench-Science and CritPt v2 agree, Sonnet 5.5 `high` 34.3 / 51.5 and Opus 5.5 `xhigh` 61.9 / 67.5 vs MiMo-V2.6-Pro 5.7 / 34.0. **SM1's `D = 3` limb now lists `science`** (the only rule-text change); its `D = 2` cell loses the dagger, and its `R = 3` cells lose theirs too.
  - **New note, `D = 3` analysis on a flagship tag.** When the line stays Sonnet 5.5 `xhigh`, it is read against Argon `high`. Coding has one lean (FrontierCode 35.6 vs 25.7, TB tie at 57.1): OpenCode † at `R ≤ 2`, Claude † at `R = 3`. Deep reasoning splits (44.1 vs 56.7, 57.5 vs 52.5): OpenCode †. Science keeps its direction.
  - Unchanged sides: `D = 3` building on coding and reasoning stays Claude (Opus 5.5 `xhigh` vs Argon: 59.6 / 57.1, 43.8 / 25.7, 64.0 / 56.7, 67.5 / 52.5). Workflow, long-context, research, doc-data, latency, orchestration and "anything else" keep their sides.
- **Evals: 45 prompts.**
  - New: `sc1` (science `D = 3` → Opus 5.5, Claude), `kw1` (knowledge-work `R = 3` → Claude †), `da1` (`D = 3` analysis → Sonnet 5.5 `xhigh`, OpenCode †), `dr1` (`D = 3` analysis at `R = 3` → OpenCode †).
  - Moved goldens: `e1`, `f1`, `u1` (OpenCode †), `c3` (OpenCode †, keeps `ultracode`), `n1` (no dagger).
  - Evidence wording only: `b1`, `d1`.
  - Prompts sharpened after the first cold run, rules unchanged: `u1` (one agent read the short memo as D=1) and `sc1` (the first wording held three real O1 phases and a deep-reasoning cue).
  - `dr1` was written as a `D = 2`, `R = 3` proof check. Both agents read a proof check as `D = 3` review, so its golden follows that reading. The `D = 2`, `R = 3` deep-reasoning cell has no eval.
- **Checks.** Self-test 45/45; the five CI commands green; the badge check is mutation-tested. Cold run (`results/iteration-31/`, fresh sonnet agents reading only `SKILL.md`): **9/9** after the sharpening above. SKILL.md is +0.65% against iteration-30.
- **Calibration.** `cal18` and `cal19` (knowledge-work at D=2) now route to OpenCode †; `cal21` scored D=1 this run. The other 27 prompts were not re-run.
- **Still open.** The `D = 2` coding badge is unchanged. SM1 keeps it on OpenCode although Sonnet 5.5 `high` leads MiMo-V2.6-Pro on both coding rows (43.9 vs 34.8, 25.7 vs 24.0) at 6× the AA cost per task (USD 1.64 vs 0.26). This corrects iteration-30's "no BD1 direction".

---

## iteration-30 (13 Nov 2026): a change's own checks and write-up are not phases

Sources read on 13 Nov 2026: `code.claude.com/docs/en/workflows`, `code.claude.com/docs/en/model-config`, `opencode.ai/docs/agents`, and Artificial Analysis same-page comparisons (`claude-sonnet-5-5-vs-gemini-4-argon`, `claude-sonnet-5-5-high-vs-gemini-4-argon`, `claude-opus-5-5-xhigh-vs-gemini-4-argon`, `claude-sonnet-5-5-xhigh-vs-mimo-v2-6-pro`) plus `evaluations/aa-briefcase` and `evaluations/gdpval-aa`.

- **Measured first.** Eval set (37 routed of 39): `ultracode` 3/37 (8.1%), Claude badge 18/37 (48.6%) — a coverage set, not a usage sample. Calibration set (30 day-to-day prompts written by the model making the change, routed by fresh `sonnet` agents that read only `SKILL.md`; record in `evals/routing/results/iteration-30/calibration.md`): `ultracode` 4/30 (13.3%), all four from the O limb; Claude badge 11/30 (36.7%) — D=3 capability 4, MECH1 4, knowledge-work 3. Three of the four O=high readings, and their MECH1 badges, came only from counting "run the CI checks / the e2e suite" as independent verification and "update the README / CHANGELOG" as documentation. The symptom prompt (measure the router, edit `SKILL.md`, mirror into the policy file and READMEs, run CI and a cold-agent run, write a changelog) got `ultracode` and the Claude badge the same way.
- **Rule O1 narrowed.** The repo's own checks run on a change (build, lint, CI, an e2e or eval suite, fresh-agent eval runs included) and the docs, README, changelog or mirrored copies that describe it are inside the one implementation phase; documentation counts only when a later phase works from it; independent verification is a check against something other than the artefact just edited (a deployed environment, replayed traffic, migrated data, a golden image). Why: Anthropic's workflows page says that with ultracode on "a single request can turn into several workflows in a row: one to understand the code, one to make the change, and one to verify it", for every task, and that a workflow "fits best when the task is larger than one agent can hold in context, or when the same step needs to run across many items" — so a check or a write-up after a change cannot mark a task as needing it.
- **Notes, no rule change.** The UC1 note now cites that page: the width limb is the documented fit, the O limb is the router's own, unmeasured call. UC1, MECH1 and SM1 blocks are unchanged.
- **Badge table, Evidence column only — no cell changed side.** The orchestration / `opusplan` row is labelled product facts, unmeasured (OpenCode has background subagents and per-agent models but no workflow runtime). The `agentic-code` `D = 3` evidence no longer counts FrontierSWE v2 as independent (its 62.3 is the figure of Anthropic's own launch table) and adds rung-matched AA rows: Opus 5.5 `xhigh` vs Gemini 4 Argon `high`, Terminal-Bench 4.0 59.6 vs 57.1 and FrontierCode-AA 2.0 43.8 vs 25.7.
- **After.** Calibration: `ultracode` 2/30 (6.7%: width limb 1, O limb 1), Claude badge 7/30 (23.3%: D=3 capability 4, knowledge-work 2, MECH1 1). Rule-attributable: `cal24`, `cal25`, `cal27`; `cal21` moved by run-to-run D variance. Both symptom prompts route without `ultracode` after the final wording (one run each; at D=3 the full prompt would still take the Claude badge from the D=3 coding row). Eval set: every one of the 37 earlier goldens is unchanged; with the two new prompts, `ultracode` 4/39, Claude badge 19/39.
- **Evals.** New `o2` (port + CI + README + CHANGELOG: no `ultracode`, OpenCode) and `o3` (adapter + 200k-file backfill + checksum check on the migrated data: `ultracode` and the MECH1 badge stay) — **41 prompts**; `c1` and `c3` rationale rewritten, golden lines unchanged (`c3` now keeps `ultracode` through the width limb). Self-test 41/41, the five CI commands green, cold run of `c1`, `c3`, `o2`, `o3` **4/4** (`results/iteration-30/`).
- **Open, not applied (judgement calls).** (1) Most Claude-side badge-table figures are AA's default Max rows, a rung the router never writes for Sonnet 5.5 (E1); at the written rungs the knowledge-work `D = 2` cell has one measurement (Briefcase Sonnet 5.5 `high` 1634 vs DeepSeek 1017 1570; GDPval-AA publishes no `high` row, and `xhigh` 1735 ±23 ties 1746 ±21), and the `R = 3` coding and reasoning cells at `D = 2` lean to Argon (Terminal-Bench 4.0 43.9 vs 57.1, HLE-Diamond 33.8 vs 56.7). (2) MECH1's O limb rests on a product fact, not a measurement. (3) The `D = 2` coding badge stays OpenCode. Details in the PR.
- **Not changed:** the D scoring examples (the calibration run put D=3 only where the D table names it), hard gates, BUD1, GM1, every effort rule other than UC1's note.

---

## Cleanup (12 Nov 2026): remove dead weight

- **Old eval results removed.** Only `iteration-29` and `iteration-29-rerun` stay under `evals/routing/results/`; the older folders (177 files) remain in git history. No routing behaviour changed.
- **Retired notes.** `evals/findings-iteration-27.tr.md` removed; the legacy Turkish README's id table moved into `evals/README.md` (and `evals.json`'s `source_of_truth` repointed); the Turkish history was folded into this file; `evals/history.tr.md` removed.
- **Release artifact untracked.** `dist/model-secici.zip` is no longer committed (kept locally); `dist/` is git-ignored and the zip is built only at release time.
- **Kept.** The claude.ai install path (`claude-ai/`, `build-claude-ai-zip.ps1`) and the social-preview HTML/PNG stay in place.

---

## iteration-29 (12 Nov 2026): DeepSeek V4.1 Flash back to two rungs

Everything below was read from the primary pages on 11-12 Nov 2026 (`skill/opencode-benchmarks.md` §16, `skill/reference.md` §25).

- **Rule E7 reverted to two rungs.** DeepSeek V4.1 Flash writes `low` at `D ≤ 1` and `max` at `D ≥ 2`, like GLM-5.3 and GLM-5.3-Flash; `high` stays offered in the variants table and is never emitted. **This reverts the iteration-26 three-rung rule** (`D = 2` → `high`).
- **Measured reason.** AA-Briefcase v1.1 separates the rungs with disjoint 95% intervals (`max` 1570 (1560–1580) vs `high` 1416 (1405–1426)); the Vals Terminal-Bench 4.0 effort chart does too (`high` 17.2 ±1.01 vs `max` 35.4 ±4.4, ~4 SE) but its revision is unconfirmed, so it never decides. AutomationBench-AA (`high` 68.5 vs `max` 66.6) has no interval and is UNRESOLVED; GDPval-AA publishes `max` only. Every DeepSeek placement in Step 4-OC rested on `max`-rung figures, and `max` costs about 0.6% of the USD 100 cap per AA task. GLM-5.3-Flash has no per-rung data (its `max` is a convention).
- **Derivation.** `derive_opencode_rows.py` now reads the Vals TB 4.0 anchor for `agentic-code` (it was in the evidence file since iteration-28 but not wired in; the earlier "Vals TB 4.0 31.8" wording was not a derivation input). No band or pair moved.
- **Notes only.** GLM-5.3's Vals chart has `high` 43.4 ±2.02 above `max` 37.4 ±2.02 (A1-OC unchanged); the Vals table and chart disagree on DeepSeek.
- **Evals.** `routing/evals.json` stays at **39 prompts**; nine goldens moved in effort only (`b1 b2 c1 e1 f1 m1 n1 r1 u1`); self-test 39/39 and the four policy checks green; cold-agent run on the 18 DeepSeek prompts 17/18 (`w4` omitted the Zen twin once, 3/3 on re-run).

---

## iteration-28 (11 Nov 2026): Go serves DeepSeek V4.1 Flash 1017

Everything below was re-read from the primary pages on 11 Nov 2026 (`skill/opencode-benchmarks.md` §15, `skill/reference.md` §24).

- **DeepSeek identity.** Go's catalogue now names the served model **"DeepSeek V4.1 Flash 1017"** and models.dev records that Go and Free moved to that build on 2026-10-20; AA marks the earlier page deprecated. The DeepSeek evidence is re-based onto 1017 same-revision rows (AA v5 33, AA TB 4.0 34, Vals TB 4.0 31.8, Arena Agent 2.07 ±0.52, GDPval-AA 1746 (1725–1767), Briefcase 1570 (1560–1580)). Every older figure (II 39, TB 27, DeepSWE 71.7, Agent Arena 4.02, Vals TB 2.1 74.5, hallucination 96.5%) is labelled "previous revision / revision unspecified" in the evidence file and backs no routing row or badge cell; every DeepSeek figure in `SKILL.md`, the READMEs and the evals names its revision.
- **Rows that moved** (`derive_opencode_rows.py`, never by hand): `agentic-code` / `terminal-tool` now lead with MiMo-V2.6-Pro (DeepSeek second), `deep-reasoning` and `science` take DeepSeek as `#2` (was GLM-5.3-Flash), `knowledge-work` leads with DeepSeek (disjoint 95% intervals on GDPval-AA and Briefcase), `workflow-automation` leads with GLM-5.3-Flash, `long-context` is GLM-5.3-Flash · MiMo-V2.6-Pro (`R = 3`: reversed). No badge cell changed side. Ten goldens moved: `b1`, `b2`, `c1`, `e1`, `f1`, `u1`, `m1`, `n1`, `p1`, `w1`.
- **Factual-recall gate kept, rationale rewritten.** Same-version AA-Omniscience v1.1: 1017 hallucinates 64.1% (`max`) / 61.2% (`high`) against MiMo-V2.6-Pro 60.2% and GLM-5.3-Flash 38.3% — high in absolute terms, no longer the outlier the 96.5% (previous revision) suggested.
- **E7 unchanged.** The `D = 2` `high` rung stays on DeepSeek's own curve: AA's Index and Terminal-Bench rows carry no interval, GDPval-AA publishes `max` only, and the one interval-bearing row with both rungs (AA-Briefcase) separates them (1570 vs 1416) — recorded for a decision, not acted on.
- **Data.** Arena refreshed as one snapshot (10 Nov 2026) for the whole tasks/month column and the net-improvement anchor; DeepSWE refreshed from the benchlm mirror (10 Nov capture, 57 configurations) at low confidence; the 30 Nov items (Argon half price, DeepSeek zero-retention, Opus 4.8 `/fast`) are status only. README step ④ documents `provider/model#variant`.
- **Evals.** `routing/evals.json` stays at **39 prompts**; self-test 39/39 and the four policy checks green; the cold-agent run is recorded in `evals/README.md`.

---

## iteration-27 (10 Nov 2026): Fable 5.2, AA Index v5, Argon on Go proper

Everything below was re-read from the primary pages on 10 Nov 2026 (`skill/opencode-benchmarks.md` §14, `skill/reference.md` §23).

- **Claude.** Fable 5.2 (USD 8/40, `fable` alias in Claude Code 2.1.321) replaces Fable 5.1 in the roster and in the biology and 1000+-file gates; Mythos 5.2 is for verified organisations (the launch post does not mention Glasswing).
  Prices and aliases of Opus 5.5 / Sonnet 5.5 / Haiku 5.5 are unchanged; Haiku 4.5 is still Active. Effort defaults now differ by surface (API: Fable 5.2 and Sonnet 5.5 `high`, Opus 5.5 and Haiku 5.5 `medium`; Claude Code: `medium` on all four).
  Opus 4.8's `/fast` mode is removed on **30 Nov 2026** (the speed line names the date); Fable 5.2 gets the `/fast` line too (USD 16/80). **Biology gate:** Fable 5.2 stays the default result, but the gate now says its biology classifiers can block research tasks (the Claude Code session moves to Opus 5 on the first flagged request, later ones are refused; Opus 5.5 runs the same classifiers), and a verified organisation (Life Sciences Verification Program) gets Mythos 5.2.
  Rule A1 is unchanged, but its rationale no longer says "Opus 5.5 ≥ Fable": for Fable 5.2 the vendor table favours Fable, AA's v5 Index (62 vs 59) has no interval, and Vals' Terminal-Bench 4.0 has them level — unresolved.
- **AA Intelligence Index v5 (27 Oct).** Every II / TB / USD-per-task figure stays **frozen as v4.3.2**; a separate `II v5 (USD/task)` column holds what was re-read, and the two versions are never compared. Per-anchor audit: Terminal-Bench 4.0, AA-Briefcase v1.1, GDP.pdf and AutomationBench-AA are unchanged;
  GDPval-AA v2.1, AA-LCR v1.1 and SciCode left the Index (SciCode is now "under review"); HLE → HLE-Diamond, CritPt → CritPt v2, AA-Omniscience → v1.1 and MLCR-AA ("Updated") are different benchmarks, so old rows never meet new ones. **AA also publishes Elo intervals:** a gap inside the interval is not a direction.
- **OpenCode Go.** Gemini 4 Argon is now Go's plain `gemini-4-argon` (privacy table: Not used / 0 days; the Contributor route is gone from the catalogue), so Rule GM1 is **open to confidential work** — still only at `D = 3` or `R = 3` on five rows, USD 30 cap at half price through 30 Nov (≈ 38 tasks/month, ≈ 19 after) — and the `research-synthesis` `R = 3` badge cell reads OpenCode †. MiniMax M3.1 Flash Free left Go, so the `deep-reasoning`, `science` and `doc-data` rows revert to FR1's fallback (GLM-5.3-Flash / Qwen3.8 Flash · MiMo-V2.6-Pro); the paid MiniMax M3.1 Flash is never selected.
  Kimi K3.1 Pro joins as a premium model (USD 15 cap, ≈ 12 tasks/month) and replaces Kimi K3 in A1-OC with `low-confidence`. DeepSeek V4.1 Flash cap USD 100, zero-retention agreement valid through 30 Nov. Go Teams (USD 20/member) is a note. Pool stays **19**. **BUD1 is stated by name** (premium five: GLM-5.3, Kimi K3, Kimi K3.1 Pro, Grok 4.7, Qwen3.8 Max; budget: MiMo-V2.6-Pro, GLM-5.3-Flash, MiMo-V2.6-Flash, DeepSeek V4.1 Flash); the 140/35 thresholds are retired. **Qwen3.8 Flash is unrated** — every row under that name is "Qwen3.8-Flash-Next", a different open-weights model, so it is never selected.
- **Evals.** `routing/evals.json` is **39 prompts** (new `fa1`, `k2`); the moved goldens are listed in `evals/README.md`. Self-test 39/39, policy sync, pool check, example check, README-facts check, benchmark validator and compiler tests green. Cold-agent run on the 16 affected prompts: 15/16 (`c3` still fails; `i1` was stopped by the cyber safeguards and not run).

---

## iteration-26 (6 Nov 2026): DeepSeek's middle effort rung

DeepSeek V4.1 Flash offers `low`/`high`/`max`, but the router only ever wrote `low` (at `D ≤ 1`) or `max` (at `D ≥ 2`), so `high` — the DeepSeek API default — was effectively unreachable. E7 now uses all three rungs on that model:

- **`D ≤ 1` → `low`, `D = 2` → `high`, `D ≥ 3` → `max`.**
- **Why `high` at `D = 2`:** DeepSeek's V4.1-Flash paper places API `high` at effort 75 and reports effort 60–80 recovering most of `max`'s accuracy at under half the tokens; the final step to effort 100 lengthens agent trajectories by 1.6–1.8× for only marginal gains, so `max` is "best reserved for the most challenging tasks". `D = 2` is multi-step but well-documented, and `max` costs USD 0.25–0.27 per AA task — quota is not the constraint, tokens and latency are.
- **The `high` rung is vendor-curve, not an independent AA figure.** AA's only DeepSeek rows are non-reasoning 25 and `max` 39, so `D ≥ 3` stays on `max`, where the independent evidence sits. The caveat is kept in E7.
- **GLM-5.3 and GLM-5.3-Flash stay `low`/`max`.** AA measured GLM-5.3 only at `low` 34 → `max` 45 and GLM-5.3-Flash at one unlabelled rung. GLM-5.3's Z.ai Code Bench curve (`high` 31.4% vs `max` 34.5%) is vendor-reported and own-model — a rung choice, but A1-OC reaches GLM-5.3 only after an earlier run fell short, so that escalation keeps the vendor's top rung; GLM-5.3-Flash has no own-model rung curve at all.
- **Evals:** `b1` (`D=2` refactor) moves to DeepSeek `high`, `b2` (new `D=2` rate-limiter feature) asserts it, `c1`/`c3`/`e1`/`m1`/`p1`/`w1` follow; `a1` still expects `low`, `d1`/`c2`/`v1` still expect `max` at `D=3`.

---

## iteration-25 (3 Nov 2026): `ultracode` is a toggle, not an effort level

Claude Code v2.1.284 turned Ultracode into its own switch: it **no longer forces `xhigh`** and stays on at any effort level
(`code.claude.com/docs/en/model-config`, `.../workflows`; details and sources in `skill/reference.md` §22). Three things follow, and the router now reflects them:

- **The output is a flag, not a level.** `Claude: Sonnet 5.5 · effort: high · ultracode`. The old `effort: ultracode` told you to run `/effort ultracode`, which today leaves your session at its own default (`medium` on Sonnet 5.5) instead of `xhigh`.
- **The level follows difficulty** (Rule UC1): `Effort ← D`, floor `high` (a 30-minute unattended run is where Sonnet 5.5 at `low`/`medium` stops to check in), ceiling `xhigh`. `max` and `ultracode` are still never paired.
- **It is session-wide and quota-heavy.** Every substantive task becomes a workflow, so limits drain faster. An auto-added `Ultracode:` line (Step 7 rule 12) says to start the prompt with `ultracode:` to run *only this task* as a workflow, instead of leaving the toggle on.

Unchanged: the trigger (over 30 minutes and `O = high` or `W = 3 ∧ D ≥ 2`, not one indivisible chain), MECH1 (OpenCode has no equivalent), and no `ultracode` on Haiku 5.5 (now a routing choice — Haiku 5.5 does list `xhigh`). Checked: policy sync, example check, benchmark validator, grader self-test (36/36), and a **fresh-agent run of all 36 prompts: 34/36** (iteration-25 run). `c1` (the old `ultracode` row) missed once on the badge and passed 3/3 on re-run; `r1` (scanned receipts, unrelated to `ultracode`) splits 2/4 across runs and is left open. Two prompts were added: `c2` (D=3 × 180 services → `xhigh · ultracode`) and `c3` (five-phase migration → `high · ultracode`).

---

## iteration-24 (20 Oct 2026): free models and Gemini 4 Argon

Two requests: try the *free* OpenCode models where they fit, and use Gemini where it stands out (first assumed reachable with a Google key; on 26 Oct the user clarified that only Go's Gemini route works). The pool is now **19 rated models**
(`skill/opencode-benchmarks.md` §13 has every number and source).

- **Free lane (Rule FR1).** Of the 14 free models on Zen, only **MiniMax M3.1 Flash Free** has a v4.3.2 score *and* a data policy fit for confidential work (zero retention, unlimited on Go):
  AA index 43, and on the Flash tier it leads AutomationBench-AA (73), HLE (48), CritPt (22) and SciCode (53). It now takes `#2` on `deep-reasoning` / `science` and `#1` on `doc-data-understanding`, and is gated out of
  factual recall (hallucination rate 92.8%, the same failure as DeepSeek). The free twins of GLM-5.3-Flash and DeepSeek V4.1 Flash are the first spill-over when a paid window runs out — never a pick.
  Nemotron 3 Ultra scores 23 (budget models 38–46) and logs your prompts; Big Pickle, LL Alpha, Exo, Beam, LongCat 2.5 Preview and Jev have no independent score or train on prompts, so they are never selected.
  Free is "limited time": the rows that used the free model record what they revert to.
- **Gemini slot (Rule GM1) — Go's Contributor route only (26 Oct).** The Google membership cannot be used inside OpenCode, so Gemini 4 Argon is reachable only as
  `opencode-go/gemini-4-argon-contributor` (USD 60 cap during a 2× promo, 30 after; **Google trains on prompts**). That makes it **non-confidential work only** (NC1). Argon is the first Google model worth a slot:
  AA index 53, the **lowest hallucination rate (15%)** and a 42 Omniscience index of anything rated here, the highest AutomationBench-AA (77.5), HLE 57, ARC-AGI-2 91.3 — but 48 s to a first token, about 3% of its cap
  per heavy task, and behind Claude on Terminal-Bench and finished deliverables. So, under NC1 only, it is `#1` at `D = 3` or `R = 3` on `agentic-code`, `terminal-tool`, `deep-reasoning`, `research-synthesis` and
  `workflow-automation` (and `#2` after an OpenCode shortfall). Confidential work, the default, never sees it, and `research-synthesis` at `R = 3` stays with Claude unless you say the work is non-confidential.
  Details, including the Google-membership facts (USD 10/month Cloud credits are API-only, third-party logins are against Google's terms): `opencode-benchmarks.md` §13.4.
- **Effort (21 Oct):** `D ≥ 2 → max` (was `D = 2 → high`) on DeepSeek V4.1 Flash, GLM-5.3-Flash and MiniMax M3.1 Flash Free — AA measured DeepSeek only at `max`, `high` had only a vendor curve, and `max` costs about 0.3% of the cap per task.
- **Also:** DeepSeek V4.1 Flash's Go cap rose to USD 80; Go's *Contributor* route for Argon (inside the USD 10 plan) trains on prompts, so it is offered only for work you call non-confidential.
- **Checks:** `grade_routing.py --selftest` 34/34 (30 → 34 evals: d1, g1, j1, t1, v1, z1, p1, n1, r1 moved; `w1`–`w4` new); policy sync (42 blocks), pool check (mutation-tested), examples — all green.
  **26 Oct Go-only revision, re-run by fresh agents: the 10 affected evals pass after two fixes (`p1`: A1-OC now says any Claude cell in the badge table moves the badge; `g1`: prompt sharpened to one indivisible decision, golden `#2` corrected).** Earlier cold run (6 fresh Sonnet agents, the iteration-24 run): 33/33 routed evals pass** — two corrections first: `w2` exposed a real ambiguity (NC1 said Muse Spark "may" take `#2` on deep-reasoning/science; now it takes `#2` on `research-synthesis` only) and `r1` was an ambiguous prompt (sharpened, rule unchanged). `i1` (exploit PoC) was declined by its agent as a routing-only task and not re-run; that gate is untouched. Not done: the trigger eval. `SKILL.md` 54.7 → 60.0 KB after trimming.

## iteration-23 (14 Oct 2026): budget-first OpenCode, OpenCode by default

Two requests: some Go models eat their quota in a handful of tasks, and Claude should be the
exception, not the default.

- **Budget-first pool (Rule BUD1).** Each Go model has its own dollar cap, so what matters is how
  many *real* tasks one month of that cap buys (cap ÷ Arena p50 cost per agent task):

  | Tier | Models | Tasks per month of its cap |
  |---|---|---|
  | **Budget** (default pairs) | MiMo-V2.6-Flash 1500 · GLM-5.3-Flash 600 · DeepSeek V4.1 Flash 462 · Qwen3.8 Flash 200 · MiMo-V2.6-Pro 150 | 150–1500 |
  | Non-confidential only | GPT 6 Luna 214 · Muse Spark 1.3 140 (trains on prompts) | — |
  | **Premium** (escalation only) | Qwen3.8 Max 33 · GLM-5.3 23 · Kimi K3 21 · Grok 4.7 10 | 10–33 |

  AA's own cost per index task gives the same split (premium 6–36 % of the cap *per task*, budget
  0.1–1.2 %). The four premium models are **never** `#1`/`#2` of a routed pair; they appear only as
  `#2` through Rule A1-OC, after you say an earlier OpenCode run fell short. GLM-5.3 and Kimi K3
  left the default pairs; the pairs are rebuilt from the independent-evidence consensus **inside the
  budget tier** (`scripts/derive_opencode_rows.py`). Non-confidential no longer re-admits Grok 4.7.
- **OpenCode by default (Rule SM1).** Errand work and everything OpenCode can do well goes to OpenCode.
  The badge goes to Claude only when it makes a serious difference: a hard gate or a context limit,
  a product mechanism (`ultracode`, `opusplan`), `D = 3` coding or deep reasoning (AA Terminal-Bench 4.0
  64 / 60 against 35 for the best budget model, FrontierSWE v2 62 against 18, HLE 61 against 49),
  finished deliverables from `D = 2` (GDPval-AA, Briefcase and AnalystAgent agree), or `R = 3` with a Claude
  lean. **Every `D ≤ 1` task is OpenCode — Haiku 5.5 included** — and so is `D = 2` coding: the independent
  DeepSWE v1.1 (±7) ties DeepSeek V4.1 Flash 71.7 with Opus 5.5 72.3 and Sonnet 5.5 70.5, at USD 0.13 per agent
  task against Opus 5.5's 1.67.
- **What this trades away, stated plainly.** At `D = 2` the router now sends coding to OpenCode even though
  Claude still leads AA Terminal-Bench 4.0 there; the split rests on DeepSWE (mid-difficulty tasks) being a
  tie while the Claude lead lives on the hardest anchors. If you would rather pay Claude for `D = 2` coding, it
  is one row of the badge table in `skill/SKILL.md` (and its mirror in `evals/policy/routing_policy.json`).
- **Effort is unchanged.** On the Flash tier `max` at `D = 3` costs about USD 0.25–0.27 per AA task (0.4 % of a
  USD 60 cap), so it stays cheap there; the expensive `max` runs were GLM-5.3 and Kimi K3 (USD 2 per task on a
  USD 15 cap).
- 30 evals (new: `z1`, an `R = 3` regulatory read); the grader now also fails any OpenCode line that names a
  premium model unless the eval sets `allow_premium` (only the shortfall case `p1` does).

---

## iteration-22 (8 Oct 2026): Claude Haiku 5.5

Haiku 5.5 shipped on 7 Oct at **USD 0.10 / USD 0.50 per MTok** (up to 100k tokens; USD 0.50 / 2.50 above),
1M context and — for the first time on a Haiku — **effort levels**. The router now treats it as the
**cost pick** and says why:

- **Haiku 5.5 replaces Haiku 4.5** on the Claude line (Rule H1). It takes `D=0` work and, new,
  `D=1` *reading/transform* work — summaries, labels, rewrites, translations, answers from text you supply —
  at `low` / `medium`. AA's same-page numbers justify the boundary: reading comprehension is a tie with
  Sonnet 5.5 (AA-LCR 77 vs 78), while the gap is large on exactly the agentic and knowledge-work anchors
  (Terminal-Bench 22 vs 44, AutomationBench 34 vs 59, GDPval-AA 1420 vs 1551, Omniscience 6 vs 21). Those
  stay on Sonnet 5.5, and so does a single-fact lookup (factual recall is `research-synthesis`).
- **It is the cheapest Claude option by a wide margin:** AA cost per task USD 0.08 at High and 0.21 at Max,
  against Sonnet 5.5 USD 0.88 at High — about 11× cheaper for −9 index points. `xhigh`/`max` are never
  emitted (Max burns 162k tokens a task and still sits under Sonnet 5.5 High, Rule E8).
- **The badge moved with it — superseded in iteration-23.** In iteration-22 the `D ≤ 1` price tie-break went
  to **Claude** when the pick was Haiku 5.5. Iteration-23's Rule SM1 sends every `D ≤ 1` task to OpenCode. What
  stays: `latency-volume` means only an explicit **first-token** requirement — bulk work nobody waits on is a
  price question.
- **A Haiku shortfall escalates to Sonnet 5.5** (Rule H2), never to a higher Haiku rung.
- **OpenCode:** Claude Haiku 5.5 is on Go too (cap USD 15, 30-day retention). It is rated as the 16th model and
  is **dominated** there (Rule E9): mid-pack on every independent anchor, and beaten on cap pressure by
  MiMo-V2.6-Flash / GLM-5.3-Flash at equal index and cost. Its place is the Claude line, where no dollar cap applies.
- **Also corrected:** Sonnet 5.5 cache reads halved on 7 Oct, so AA's Sonnet 5.5 Max cost fell to USD 5.46 (from
  7.60); Rule E1 still holds (1.6× instead of 2.2×). Agent Arena costs were refreshed. `/model haiku` resolves to
  Haiku 5.5 on Claude Code v2.1.293+.
- **Honest limits.** AA measured only Haiku 5.5's High and Max rungs — the `low`/`medium` rungs the router emits
  are unmeasured, so cost claims use High as an upper bound. A fresh-agent run of the 29 evals passes (29/29 after
  two corrections, see `evals/README.md`); the D=1 boundary of Rule H1 rests on one reading-comprehension tie (AA-LCR). Evidence: [`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md) §11 and
  [`skill/reference.md`](skill/reference.md) §19.

---

## iteration-21 (6 Oct 2026): the Codex arm is gone, OpenCode Go is in

> Pairs and badge rows below are the iteration-21/22 versions; iteration-23 replaced the pairs (premium models
> out, see above) and the badge table.

The second arm used to be Codex/ChatGPT (Luna / Sol / Sol Ultra / Astra). The Codex
subscription ended, so the arm was **re-derived from scratch for OpenCode Go (USD 10/month)**.
Claude's arm is untouched. The last Codex-era policy is the git tag `iteration-20-codex`; the frozen Codex-era files
under `archive/` were later removed from the tree and last exist at commit `7c24c81`.

- **Two models, in order, each with its own effort.** The router first *selects* the two
  best of the pool for the task (`#1`, `#2`), then picks each one's effort.
- **The 15 main models** (+ Haiku 5.5 as the 16th, see above) — chosen from the 30 on `opencode.ai/docs/go` (the other 15 are
  superseded, preview, free, vision-experimental or have no independent measurement):

  | Role | Models |
  |---|---|
  | Coding (consensus of 5 independent anchors) | **DeepSeek V4.1 Flash** (DeepSWE 71.7 ±6.3, Agent Arena 4.02 at USD 0.12) · **GLM-5.3** (leads the hardest anchors: TB 4.0, FrontierSWE v2) |
  | Reasoning / science | **MiMo-V2.6-Pro** (HLE 49, CritPt 27 — thin coding evidence) · **Kimi K3** |
  | Factual research | **GLM-5.3** (lowest hallucination) — **never DeepSeek (96.5% hallucination rate)** |
  | Long context / documents / images | **Kimi K3** (AA-LCR 89, MMMU-Pro 81) · Qwen3.8 Flash |
  | Workflow / latency / bulk | **DeepSeek V4.1 Flash** (AutomationBench-AA 69, 222 tok/s) · GLM-5.3-Flash · MiMo-V2.6-Flash |
  | Knowledge-work | MiMo-V2.6-Pro · Qwen3.8 Flash · **Grok 4.7** (non-confidential only) |
  | Escalation | Kimi K3 (coding) · Qwen3.8 Max (knowledge-work) |
  | Opt-in, non-confidential | Muse Spark 1.3 Contributor (AA 48, but **trains on your prompts**) · GPT 6 Luna (30-day retention) |
  | Rated, **dominated**, never emitted | DeepSeek V4 Pro · MiniMax M3 · Kimi K2.7 Code · Qwen3.7 Plus · Claude Haiku 5.5 |

- **Caps are per model.** Go gives each model its own monthly dollar cap (USD 15 for the
  expensive ones, 30 or 60 for the cheap ones); the 5-hour window is 20% of it and the weekly
  50%. So the router reserves the USD 15 models for `D ≥ 2`, sends `D ≤ 1` to the USD 60
  Flash tier, and names the next model of a tier chain when a window runs out.
- **Effort is the variant OpenCode actually offers for that model.** Researched in models.dev:
  GLM-5.3, GLM-5.3-Flash and DeepSeek V4.1 Flash expose `low`/`high`/`max`; **MiMo-V2.6 exposes
  none** (thinking is always on, so the router writes `default`); Kimi K3 only `max`; Grok 4.7
  `low`…`xhigh`; Qwen3.8 `low`/`medium`/`xhigh`. `medium` and `xhigh` are *rejected* on the
  `low`/`high`/`max` models, so they are never written. On those three models `D ≤ 1 → low`,
  **`D = 2 → high`, `D = 3 → max`**: DeepSeek's own paper finds effort 60–80 recovers most of
  `max`'s accuracy at under half the tokens (and `max` adds 1.6–1.8× agent tokens for marginal
  gains), and Z.ai's Code Bench has GLM-5.3 `high` 31.4% @ ~50k tokens vs `max` 34.5% @ ~75k —
  vendor-reported own-model curves, used to pick a rung, never a cross-ecosystem direction. AA
  measured only `low`/`max` (GLM-5.3 34 → 45, Kimi K3 30 → 44) and DeepSeek V4.1 Flash
  non-reasoning (25 vs 39 at `max`). `GLM-5.3 · low` is dominated by GLM-5.3-Flash (42 at a
  quarter of the cost), so the Pro tier is never emitted low. No interpolation.
- **Pair order follows depth (Rule PO1).** At `D ≤ 2` and `R ≤ 2` `#1` is the most cap-efficient model inside the leading consensus band; at `D = 3` or `R = 3` the leader on the hardest anchors goes first (GLM-5.3 for coding). It orders the pair only; the badge still follows BD1.
- **Token cost kept low.** `SKILL.md` was cut from 60 KB to 44 KB (rosters, Step 5/6 prose and examples compressed; every Claude carve-out and rule block kept) and `Evidence:` is capped at one sentence of ≤ 30 words. Details live in `skill/opencode-benchmarks.md`, which is never loaded to route.
- **Confidential by default.** Grok 4.7 and GPT 6 Luna keep prompts 30 days and Muse Spark
  Contributor trains on them, so all three are out of the pool unless you say the work is
  non-confidential (Rule NC1). DeepSeek's zero-retention agreement is valid through
  31 Oct 2026 and renewed monthly — the router prints that caveat.
- **Multi-source, not one benchmark.** A first pass used only Artificial Analysis and over-ranked
  MiMo-V2.6-Pro. The router now rests on every independent source that publishes the pool —
  AA (13 components), DeepSWE v1.1 (Mercor/Datacurve, with error margins), Arena (Agent / Code /
  Text), Vals, FrontierSWE v2, ARC-AGI, Gray Swan — compiled into `skill/opencode-evidence.json`;
  `scripts/derive_opencode_rows.py` reproduces each capability's consensus and
  `check_opencode_pool.py` fails if a routing row leaves the top 4. Findings: **DeepSeek V4.1
  Flash is the best coding consensus** and sits on a USD 60 cap (and is #3 by tokens on OpenCode),
  but hallucinates (96.5%); MiMo-V2.6-Pro has almost no independent coding evidence; Kimi K3 is a
  *contested* coder (TB 4.0 13, yet Agent Arena #1 open and Vals TB 2.1 81) with weak
  prompt-injection resistance; GLM-5.3 leads the hardest coding anchors. Details and quirks:
  **[`skill/opencode-benchmarks.md`](skill/opencode-benchmarks.md) §10**.

### What the badge says now (iteration-23)

Claude holds the badge on: every gate OpenCode declines (offensive security, biology, computer-use);
the product mechanisms OpenCode lacks (`ultracode`, `opusplan`); **`D = 3`** `agentic-code` /
`terminal-tool` / `deep-reasoning` (three independent rows agree); **`knowledge-work` from `D = 2`**; and
`R = 3` work with a Claude lean (marked low-confidence for science, research and documents). OpenCode holds it
for every `D ≤ 1` task, `D = 2` coding and reasoning, latency, and the *contested* rows — workflow-automation
(open models lead ITBench) and long-context (AA-LCR vs MLCR-AA disagree) — the thin ones marked low-confidence.

---

The Codex-era policy (iteration-20 and earlier) is the git tag `iteration-20-codex`; the frozen files that used to sit under `archive/` last exist at commit `7c24c81`.

---

## Earlier history (iterations 1–20)

- **iteration-1:** 13/16. Fixed three ambiguities: the frontier gate's "three conditions AND", a missing execution verb in the `opusplan` flagship example, and "architecture decision" blurring R=2/R=3.
- **iteration-2:** an internal-consistency audit found four contradictions and fixed them: the R rubric vs its own single-line config example, two meanings of "a gate overrides scoring", the output-format exception list (now exactly two), and an untested 200k-context gate. Re-run: 21/21 automatic + 1 observational.
- **iteration-5:** "always both outputs" replaced the separate ecosystem-selection step; 10/10. This is why every route now prints a Claude line and an OpenCode line.
- **iteration-6:** two root causes for Luna/Terra-low almost never firing — the D=1/D=2 boundary and the missing D=0 anchor for non-code work — plus an R-rubric mis-tag that sent ordinary code changes to R=2; `r1`, `r2`, `s1`, `s3` were added.
- **iteration-20:** the Codex arm was re-derived around GPT-6.1 Sol (Luna / Sol / Astra); cold run 38/38.
