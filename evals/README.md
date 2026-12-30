# Evals

`evals/routing/evals.json` is the deterministic regression set (prompts, expected
lines and goldens). `evals/routing/grade_routing.py` grades raw agent outputs
against it with regexes — no LLM in the loop:

```bash
python evals/routing/grade_routing.py --selftest --results-dir /tmp/selftest
python evals/routing/grade_routing.py --results-dir <dir-with-eval-<id>.txt-files>
```

`evals/policy/routing_policy.json` is the machine-readable mirror of the rules in
`skill/SKILL.md`; `scripts/check_policy_sync.py` proves the two agree. Rule-change
history is in [`../CHANGELOG.md`](../CHANGELOG.md).

## Latest cold runs (summary)

Raw outputs (`evals/routing/results/`, ~3,270 files) were removed from the tree
in the lean-tree cleanup. They remain in git history at commit
`0120e45e89be95b021e47ca1010d5fc18ad5adb4` (the last commit before that cleanup);
retrieve with e.g. `git checkout 0120e45e -- evals/routing/results/iteration-78`
in a scratch clone. History was not rewritten and nothing was force-pushed.

| Run | Result |
|---|---|
| iteration-77, full set (`iteration-77-full`) | Opus 5.6: 82/82 · Sonnet 5.6: 81/82 |
| iteration-77, targeted (`y1`, Haiku-line and research-synthesis cases ×3, Sonnet + Opus 5.6) | 54/54 |
| iteration-78, Argon-`#1` cases ×3 (Sonnet + Opus 5.6) | 24/24 cases on both models · 143/144 runs |
| iteration-79, full set ×3 | Opus 5.6: 82/82 · Sonnet 5.6: 79/82 (`sc1`, `c2` 0/3, `ag5` 1/3; within 4 of 20 runs of iteration-78) |
| iteration-80, targeted sanity (agent subagents ×3 per variant, grader-scored) | `sc1` old 3/3 · B 3/3; `c2` old 3/3 · A 3/3. The `claude -p` 20-run protocol was aborted at 8/80 (5-hour usage 86%, owner waived further Claude runs); the Sonnet conditions are not measured — see [`../CHANGELOG.md`](../CHANGELOG.md) |

The trigger eval (`evals/trigger/`) separately tests whether the skill's
`description:` frontmatter fires on the right prompts; re-run it only when that
line changes.
