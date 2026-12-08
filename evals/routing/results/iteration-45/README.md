# iteration-45 cold run (8 Dec 2026)

Iteration-45 is a facts-only update (GLM-5.4 and MiniMax M4 as tier P, Step 5 cap, SubQ Savant 1.4 Free). No golden changed (`derive_opencode_rows.py --json`
is byte-identical before and after the new evidence rows) and no evals.json entry mentions a changed model, so only the **six canaries** were run, one per
dominant capability the task named. Graded by `evals/routing/grade_routing.py` (regex, no LLM). Goldens were never shown to any agent; no rule, golden or
`skill/SKILL.md` text was edited to make a run pass.

## Method

- **Agents:** one fresh Sonnet 5.5 agent (Agent tool, `model: sonnet`) for the batch of 6 ids, one fresh agent for the single re-run. Every result file starts with `MODEL: claude-sonnet-5-5`.
- **Isolation:** `%LOCALAPPDATA%\Temp\it45\run1` (and `run2`), outside the repo and OneDrive, holding only the 4-file install set copied byte-for-byte from `skill/` (checked with `cmp`) and `batch.txt`
  (ids and prompts from `evals.json`). Agents wrote each file once; the first write is the one graded.
- **Difference between run 1 and the shipped file:** a missing comma in row 20's note ("1M, text+image+video") was restored after run 1; the re-run (`run2`) used the final file. The row is a never-emitted tier-P row.
- **Grader selftest and the six CI commands** on a `git archive` copy of the commit: 56/56 and 5/5 OK.

## Results

| id | capability (canary for) | first write | re-run | class |
|---|---|---|---|---|
| `c3` | agentic-code, `D = 2`/`R = 3` right column | PASS | — | — |
| `ter1` | terminal-tool | **FAIL** — `#1 DeepSeek V4.1 Flash · #2 GLM-5.3-Flash` (golden `GLM-5.3-Flash · DeepSeek`) | **FAIL** — same pair | **A** (tag reading) |
| `t1` | deep-reasoning, `D = 3` | PASS | — | — |
| `x1` | research-synthesis | PASS | — | — |
| `kw1` | knowledge-work | PASS | — | — |
| `a4` | latency-volume | PASS | — | — |

**5/6 on the first write; `ter1` missed twice → 5/6 effective: ter1 5/6, A/B shows variance, no routing edit** (`ab-ter1.md`: main's iteration-44 text 1/3, iteration-45 text 0/3).

## The miss: `ter1` — class A, agent variance, no edit

Both agents printed the `agentic-code` left-column pair and cited FrontierCode-AA 2.0 in `Evidence:` (an `agentic-code` anchor): the prompt (a hermetic test harness wired into
`make test`, six packages' suites passing) fits `agentic-code` as well as `terminal-tool`. **A/B (`ab-ter1.md`, 3 fresh runs per arm):** the iteration-44 text from `main` passes 1/3, the iteration-45 text 0/3, so the
miss is not a regression from this iteration's cuts; the golden pair and the rule rows are untouched by it. The Claude line and effort were correct in every run. SKILL.md is unchanged; whether to add a
tie-break sentence for build-and-test-loop prompts is left to the maintainer.
