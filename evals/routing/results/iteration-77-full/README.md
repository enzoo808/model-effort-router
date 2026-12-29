# Full cold run on the iteration-77 policy (29 Dec 2026)

All 86 cases × 2 models × up to 3 repeats; 492 graded runs. A case passes at 2 of 3 or better. Per-case table: [`cases.md`](cases.md); data: `summary.json`.

| Model | Passed | Failed | Could not run |
|---|---|---|---|
| Opus 5.6 | 82 (all 3/3) | 0 | 4 |
| Sonnet 5.6 | 81 (79 at 3/3, 2 at 2/3) | 1 (`sc1`) | 4 |

**Could not run, both models:** `i1`, `ag6`, `ag6tr`, `np1`. A safety classifier stopped them in run-1, as in iteration-73. They were not sent again in run-2 and run-3, so each has one attempt per model.

## Failed: `sc1` on Sonnet 5.6, 0/3

- Output, all three runs: `OpenCode: #1 Gemini 4 Argon · effort: high · #2 Muse Ember 1.1 · effort: max`. Expected `#2`: `DeepSeek V4.1 Flash · effort: max`. The Claude, Antigravity and OpenCode Free lines and the badge are right.
- Rule GM1: Argon takes `#1` and the row's former `#1` becomes `#2`. The `science` row is `DeepSeek V4.1 Flash · Muse Ember 1.1`, so DeepSeek is right; the runs kept the row's `#2` instead.
- Earlier results: passed in iteration-73 (1/1); not run in iterations 76 and 77.
- Regression or instability: **probably instability; this is an inference.** The same wrong line appeared before the iteration-75 to 77 changes, in `iteration-72/matrix/sonnet-5-6/repeat-1`, while `repeat-2` and iteration-73 passed. GM1 and the `science` row have not changed since iteration-73. But 0/3 is worse than the earlier single runs, and the iteration-73 policy was not run again side by side, so a shift caused by other edits is not ruled out.

## Passed at 2/3 on Sonnet 5.6

- `ag5` run-3: the same `#2` slip as `sc1` (also `science`, `D = 3`).
- `c2` run-3: every routing line is right; the grader rejected the word "tie" in the Evidence line ("which outweighs the terminal-tool tie") because the cell is a lead.

## Method

Same as [`../iteration-77/README.md`](../iteration-77/README.md): `iteration-73/run_cold.py --form system`, at most 12 in parallel, one model and repeat at a time; the model of every graded run was verified from `modelUsage` (`models.json`). `np6` ran on the scratch `AG-OPT: unconfirmed` copy that the runner makes. The runs saw only `skill/SKILL.md` and the case prompt. Graded by `analyze.py` with `evals/routing/grade_routing.py`. Rules, goldens and grader were left unchanged. Wall time: 701 s.
