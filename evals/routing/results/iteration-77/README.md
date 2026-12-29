# Cold run of the Rule H1 wording fix (29 Dec 2026)

54 runs: 9 cases × 2 models × 3 repeats. All 54 ran; no classifier stop. A case passes at 2 of 3 or better.

| Case | Claude line expected | Sonnet 5.6 | Opus 5.6 |
|---|---|---|---|
| `y1` | Sonnet 5.6 `low` | 3/3 (iteration-76: 0/3) | 3/3 |
| `x1` | Opus 5.6 `low` | 3/3 | 3/3 |
| `z1` | Opus 5.6 `low` | 3/3 | 3/3 |
| `a1` | Haiku 5.5 `low` | 3/3 | 3/3 |
| `a2` | Haiku 5.5 `medium` | 3/3 | 3/3 |
| `a4` | Haiku 5.5 `low` | 3/3 | 3/3 |
| `w4` | Haiku 5.5 `low` | 3/3 | 3/3 |
| `tg3` | Haiku 5.5 `medium` | 3/3 | 3/3 |
| `np4` | Haiku 5.5 `low` | 3/3 | 3/3 |

Case choice: `y1`, every case whose expected Claude line is Haiku, and every `research-synthesis` case. The other cases were not run.

The runs used the final H1 text; only the `routing-policy-version` comment in `SKILL.md` still said iteration-76 and was raised afterwards.

## Method

Same as [`../iteration-76/README.md`](../iteration-76/README.md): `iteration-73/run_cold.py --form system`, at most 12 in parallel, model of every run verified from `modelUsage` (`models.json`), graded with `evals/routing/grade_routing.py`. Wall time: 84 s.
