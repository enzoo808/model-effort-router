# ter1 A/B cold run (8 Dec 2026)

Question: is the `ter1` miss of the iteration-45 cold run a regression from the iteration-45 text, or agent variance? Same prompt (`evals.json` id `ter1`), same grader, goldens never shown.

- **Arm A** = the 4-file install set from `git archive main` (iteration-44, marker `iteration-44`); **arm B** = the same four files from branch `iteration-45` (commit 21ac555, marker `iteration-45`).
- Each run: a fresh isolated folder under `%LOCALAPPDATA%\Temp\it45ab` with only that arm's four files and `batch.txt`; a fresh Sonnet 5.5 subagent (Agent tool) read SKILL.md and routed the prompt; the first written answer counts. 3 runs per arm, run in one batch. Raw answers: `ab/eval-ter1-<run>.txt`.
- Golden pair: `GLM-5.3-Flash · DeepSeek V4.1 Flash` (the `terminal-tool` left column); the Claude line (`Sonnet 5.5 · high`) was correct in all six.

| run | arm | OpenCode pair printed | dominant tag named in Evidence | result | class |
|---|---|---|---|---|---|
| A1 | main (iteration-44) | `GLM-5.3-Flash · DeepSeek V4.1 Flash` | terminal-tool | pass | — |
| A2 | main (iteration-44) | `DeepSeek V4.1 Flash · GLM-5.3-Flash` | not named (FrontierCode cited) | miss | A (tag reading) |
| A3 | main (iteration-44) | `DeepSeek V4.1 Flash · GLM-5.3-Flash` | terminal-tool + agentic-code | miss | A (tag reading) |
| B1 | iteration-45 | `DeepSeek V4.1 Flash · GLM-5.3-Flash` | not named (FrontierCode cited) | miss | A (tag reading) |
| B2 | iteration-45 | `DeepSeek V4.1 Flash · GLM-5.3-Flash` | not named (FrontierCode cited) | miss | A (tag reading) |
| B3 | iteration-45 | `DeepSeek V4.1 Flash · GLM-5.3-Flash` | agentic-code | miss | A (tag reading) |

**Arm A (iteration-44 text) 1/3, arm B (iteration-45 text) 0/3.** The decision rule ("arm A passes at least 2 of 3 and arm B at most 1 of 3 ⇒ regression") is **not** met: the previous text misses the same way
in two of three runs, always with the `agentic-code` left-column pair (`DeepSeek · GLM-5.3-Flash`) and Evidence citing FrontierCode-AA 2.0. The miss is agent variance in an existing eval (class A, tag reading:
a test-harness build that wires into `make test` reads as `agentic-code` as often as `terminal-tool`), not a regression from the iteration-45 cuts. No routing edit was made; `skill/SKILL.md` is unchanged.
