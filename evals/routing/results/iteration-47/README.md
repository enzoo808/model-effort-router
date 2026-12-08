# iteration-47 cold run (8 Dec 2026)

38 English evals after the iteration-47 changes (capability-first badge CF1, four-line contract, Antigravity picked by
performance). Graded by `evals/routing/grade_routing.py` (regex, no LLM) against the final goldens. Branch `iteration-47`.

**First write: 35/38 against the final goldens. Every one of the 38 outputs, and of the 23 re-run outputs, carries the four lines
`Claude:`, `Antigravity:`, `OpenCode:`, `Evidence:` in that order (a `Clarify:` output is exempt; checked by script over all 61 files).**
After the clarity fixes below, the missed evals pass: `j1` 3/3 and `ag1` 3/3 on the fixed text, `fa1` and `ctx1` 1/1.

## Method

- **Agents:** 5 fresh Claude Sonnet 5.5 agents (Agent tool `model: sonnet`), batches of 8 (the last of 6). A later round used
  one fresh agent per run. The Turkish mirrors were checked by scripts only (`check_mirror_rules.py`, `check_policy_sync.py`,
  `check_antigravity.py`), not by agents.
- **Isolation:** a temp folder outside the repo held only the 4-file install set (`SKILL.md`, `reference.md`,
  `opencode-benchmarks.md`, `opencode-evidence.json`) and the prompts. Agents never saw the repo, `evals/`, goldens or CHANGELOG.
  First write counts (`eval-<id>.txt` here); re-runs are in `rerun/` (`out2` = arm A `git archive main`, iteration-46, and arm B
  on the branch; `out3` = after the MECH1 and tag edits; `out4` = after the R=3 example).
- **Coverage:** every badge-table row at D=2 and D=3, R≤2 and R=3, every gate (offensive, bio, TG1, computer-use,
  latency-volume, context over 512k), the new evals (`lc1`, `lim1`, `kw2`, `ctx1`) and the 6 canaries.
- **Classes:** A = a gap or ambiguity in the router text (fixed by the smallest clarity edit); B = a golden, grader or prompt
  mismatch (fixed there); C = agent variance (arm A misses at least 2 of 3); N = no action.

## Result

| eval | first write | class | what happened |
|---|---|---|---|
| 35 evals (all others) | pass | N | |
| `j1` | miss: plan `xhigh`, golden `max` | A | The English R=3 text lacked the "auth architecture for N services" example that the Turkish mirror carries. Arm A (iteration-46) missed 1/3 the same way, so not variance. Re-runs after the first fixes also said `tie` in Evidence when MECH1 decided (3/3 on the branch); MECH1 now says the table's marks do not apply when it decides. Final: 3/3 pass (`rerun/out2`, `out3`, `out4`). |
| `ag1` | miss: `#2 Hy4`, golden `GLM-5.3` | A | The agent read "reconcile conflicting contract clauses" as a second tag, deep-reasoning. Arm A missed 1/3, arm B 1/3, so not variance. Step 3 now says reconciling requirements across modules is `agentic-code` alone. Final: 3/3 pass. |
| `fa1` | miss: Evidence said `tie`, golden said lead | B | After a Claude shortfall the badge goes to the first other arm *with the mark the table shows*; CF1 (e), the Turkish mirror and `derive_goldens.py` now say so. 1/1 pass. |
| `ctx1` | miss: read as D=1 (mechanical enumeration) | B | The prompt was a mechanical read; rewritten as a synthesis ask (prompt change only, no rule change). 1/1 pass. |

Arm A on `j1`/`ag1` also prints `Antigravity: use Claude — confidential work (Rule AG1)`, which is the iteration-46 rule, not a miss.
`grading.json` holds the first-write grading (73 evals; the 35 not run here are skipped).
