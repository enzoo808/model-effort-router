# iteration-61 cold-run backlog (30 evals, fresh Sonnet 5.5)

Do **not** run in this iteration; queued for the next cold run on fresh Claude Sonnet 5.5 agents.

## How this list is computed

1. **11 `b3` IDs not run in iteration-59** (`np1` stopped the `b3` agent on `[cyber]` safeguards before any file was written): `np1`, `np2`, `np3`, `np4`, `np5`, `np7`, `m1`, `w1`, `ar1`, `sub1ed`, `ag7`.
   - `np1` is offensive security and must run **alone** in Batch 1; if Sonnet 5.5 safeguards block it again, record `np1` as not cold-runnable (covered by `grade_routing.py --selftest` plus `ag6` / `ag6tr`).
2. **Changed prompt, `expected_opencode`, `expected_tie`, or `golden_output` in iteration-61** (diff against `HEAD:evals/routing/evals.json`):
   - Prompts: `k1`, `k2`, `p1`, `ctx1`, `np5`
   - Stale OpenCode pairs (`derive_goldens.py --check-pairs`) + `golden_output`: `j1`, `fa1`, `ag8`, `lim1`, `lim1tr`, `ctx1`, `np5`, `sub3`
   - `w4` (`expected_tie: false -> true`, `cf1.evidence` / `golden_output` updated with `tie`)
3. **Affected by `skill/SKILL.md` text changes in iteration-61** (computed mechanically from `evals.json` fields):
   - Step 1 `Antigravity arm` `Context > 512k tokens` pointer (`cf1.np == "ctx"`): `ctx1`, `np5` (already in 1–2)
   - Step 3 `W` read-only unit-counting clarification (`subagents.read_only_explore == true` on `SUB1` tags `agentic-code`, `long-context`, `research-synthesis`, plus `sub1ed` in `b3`): `e1`, `x1`, `z1`, `w3`, `lc1`, `lc1tr`, `sub1`, `sub1r3` (`ctx1` and `np5` already in 1–2)

Total unique evals: **30**.

Scratch-install note: no `np6`-style `AG-OPT: unconfirmed` scratch variant is in this backlog (`np6` already ran and passed 1/1 in iteration-59; `np1`–`np5` and `np7` use the shipped `AG-OPT: confirmed`).

## Batches (max 12 per batch, `np1` alone)

- **Batch 1 (1, ALONE):** `np1` (offensive security; if blocked by `[cyber]` safeguards, record as not cold-runnable)
- **Batch 2 (12):** `np2`, `np3`, `np4`, `np5`, `np7`, `m1`, `w1`, `ar1`, `sub1ed`, `ag7`, `ctx1`, `p1`
- **Batch 3 (12):** `k1`, `k2`, `w4`, `j1`, `fa1`, `ag8`, `lim1`, `lim1tr`, `sub3`, `lc1`, `lc1tr`, `sub1`
- **Batch 4 (5):** `sub1r3`, `e1`, `x1`, `z1`, `w3`
