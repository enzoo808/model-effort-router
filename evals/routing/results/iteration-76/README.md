# Cold run of the iteration-75 queue on the iteration-76 policy (29 Dec 2026)

42 runs: 7 cases × 2 models × 3 repeats. All 42 ran; no classifier stop. A case passes at 2 of 3 or better.

| Case | Sonnet 5.6 | Opus 5.6 |
|---|---|---|
| `u1` | 3/3 | 3/3 |
| `ag1` | 3/3 | 3/3 |
| `np6` (scratch `AG-OPT: unconfirmed` copy) | 3/3 | 3/3 |
| `z1` | 3/3 | 3/3 |
| `x1` | 3/3 | 3/3 |
| `y1` | **0/3 — fail** | 3/3 |
| `r1` | 3/3 | 3/3 |

## `y1` on Sonnet 5.6

- Output, all three runs: `Claude: Haiku 5.5 · effort: low`. Expected: `Claude: Sonnet 5.6 · effort: low`. Every other line, the badge included, is right.
- Rule H1 excludes `research-synthesis` from Haiku. The runs treat the lookup as factual recall on the OpenCode line (DeepSeek is removed) but still give the Claude line to Haiku. The likely reading is "`D = 0` and `W = 0`, so Haiku" without the `research-synthesis` exclusion; the output does not print the tag, so this is an inference.
- Not new: the same wrong line appeared in `iteration-72/matrix/sonnet-5-6/repeat-1`, while `repeat-2` and the single iteration-73 run passed. Iterations 75 and 76 did not change the H1 text.
- Rules, goldens and grader were left unchanged.

## Method

`iteration-73/run_cold.py` with `--form system`: isolated `claude -p` with the full model id, empty temporary folder, no tools, MCP servers, settings, memory, CLAUDE.md or user skills (the CLI still registers its built-in skills, but without tools they cannot be called), parent `CLAUDE_*` variables removed, only the current `skill/SKILL.md` as system prompt. At most 12 in parallel. The model of every run was verified from `modelUsage` (`models.json`). Graded with `evals/routing/grade_routing.py`. Wall time: 196 s.
