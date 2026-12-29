# Cold run on the iteration-78 policy (29 Dec 2026)

The 24 cases whose expected OpenCode `#1` is Gemini 4 Argon, × 2 models × 3 repeats; 144 graded runs. A case passes at 2 of 3 or better. Per-case table: [`cases.md`](cases.md); data: `summary.json`.

| Model | Cases passed | Runs passed |
|---|---|---|
| Sonnet 5.6 | 24/24 | 71/72 |
| Opus 5.6 | 24/24 | 72/72 |

- `sc1` on Sonnet: 0/3 (iteration-77-full) → 3/3.
- **Left over:** `ag5` run-3 on Sonnet still wrote `#2 Muse Ember 1.1` (2/3, the same score as before). The slip is rarer, not proven gone: three repeats per case cannot show that.

## Rounds

1. Table cells only (`GM1 right: #1 Argon · #2 …`): `sc1` 1/3 and `ag5` 3/3 on Sonnet, 6/6 on Opus. Outputs in `round-1/`. The two wrong answers repeated the "race condition" worked example, whose `#2` comes from two tags (PO1).
2. Plus a note on that example and a pointer in Rule GM1: `sc1` 3/3, `ag5` 2/3 on Sonnet, 6/6 on Opus. The other 22 cases ran on this text, which is the shipped `skill/SKILL.md`.

## Method

Same as [`../iteration-77-full/README.md`](../iteration-77-full/README.md): `iteration-73/run_cold.py --form system`, at most 12 in parallel, the model of every run verified from `modelUsage` (`models.json`), graded by `analyze.py` with `evals/routing/grade_routing.py`. Goldens and grader unchanged.
