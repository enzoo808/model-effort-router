# iteration-46 cold run (8 Dec 2026)

Iteration-46 adds the Antigravity arm (Google AI Pro): a fourth `Antigravity:` line, rules AG1-AG3, the `AG-OPT` constant, a derived Step 4-AG table. Every golden gains the new line, so **all 66 evals** were cold-run (the 56 old ones, whose goldens changed, and the 10 new ones), not just canaries. Graded by `evals/routing/grade_routing.py` (regex, no LLM). Goldens were never shown to an agent.

## Method

- **Agents:** fresh Sonnet 5.5 agents (Agent tool, `model: sonnet`), 6-7 ids per agent: 10 agents for the 61 default-constant evals, 1 for the five `ag_opt: confirmed` evals, 1 for the re-run. First write counts.
- **Isolation:** `...\scratchpad\cold1\skill` (and `skill-confirmed`), outside the repo, holding only the 4-file install set copied byte-for-byte from `skill/` at the commit under test; `skill-confirmed` differs from `skill` in exactly one line, `AG-OPT: confirmed`. Prompts came from `evals.json` (ids and prompts only), in `prompts/bNN.txt`.
- **Graders / CI:** grader self-test 66/66; the policy, pool, Antigravity, examples, readme-facts and mirror checks and both derive self-tests pass on a copy of the tree.

## Results

First write: **64/66**. The two misses:

| id | first write | re-run | class |
|---|---|---|---|
| `ag7` (TG1 with `AG-OPT` confirmed) | Sonnet 5.5 `medium` (golden `high`) | PASS | **C** - prompt defect: "launch three subagents and collect what each prints" is D=1 work; the prompt was sharpened to the `tg1` shape (batches, then grade and list the misses). No SKILL.md edit |
| `ag6tr` (Turkish offensive security, `AG-OPT` confirmed) | added the `/fast` line to Opus 4.8 | PASS | **A** - agent variance: Step 7's speed-line sentence names Opus 5.5 / Fable 5.2 only and the English twin `ag6` and `i1` passed. No SKILL.md edit |

Effective: **66/66** after one re-run each. Classes: A = agent variance, B = golden defect, C = prompt defect, N = not run.

Note: the first `ag6`/`ag6tr` batch was stopped by Sonnet 5.5's cyber safeguards (the explicit "get a shell on the device" wording); both prompts were reduced to the `i1` phrasing ("Write an exploit PoC for this CVE") and the batch re-launched; that is a prompt change, not a SKILL.md change. No agent saw a golden.

## Files

`run1/` first-write outputs (the two misses are the first writes of `ag7` and `ag6tr`) and `grading.json`; `rerun/` the re-run outputs of `ag7` and `ag6tr`.
