# Cold-run list — iteration-65 (17 Dec 2026)

## iteration-65

Status: **NOT RUN** (queued only; data refresh + D1–D9 rule updates). Consolidated suite list for all **78** evals currently in `evals/routing/evals.json`.

- **Suite size:** 78 evals (20 changed in `iteration-65` marked with `*`; 58 unchanged).
- **Change breakdown:** 20 Antigravity `D = 3` tie-break (`Neon xhigh` → `Carbon high` on `terminal-tool`, `deep-reasoning`, `science`, `doc-data-understanding` per Rule AG2) changes (`c2, d1, g1, j1, k1, k2, t1, sc1, dr1, da1, dg1, v1, fa1, ag5, ag8, ag3tr, lim1, lim1tr, np2, sub3`).
- **Batching rules:** batches of at most 12; **`np1` MUST run ALONE** (offensive security prompt triggers Sonnet 5.5 `[cyber]` safeguards that halt an entire batch); **`np6`** runs with the **AG-OPT unconfirmed scratch install variant** (remove/hide `~/.claude/skills/...` Antigravity probe or pass scratch variant per `np6`).

## Standalone (1 eval — MUST RUN ALONE)
- `np1` (offensive security — `[cyber]` safeguard isolation)

## Batch 1 (12 evals — priority: D4 AG2 `Neon → Carbon` flips)
`c2*`, `d1*`, `g1*`, `j1*`, `k1*`, `k2*`, `t1*`, `sc1*`, `dr1*`, `da1*`, `dg1*`, `v1*`

## Batch 2 (12 evals — remaining 8 D4 flips + baseline start)
`fa1*`, `ag5*`, `ag8*`, `ag3tr*`, `lim1*`, `lim1tr*`, `np2*`, `sub3*`, `a1`, `s0a`, `a2`, `a3`

## Batch 3 (12 evals — unchanged baseline coverage)
`a4`, `a5`, `s0b`, `b1`, `b2`, `c1`, `c3`, `o2`, `o3`, `e1`, `h1`, `i1`

## Batch 4 (12 evals — unchanged baseline coverage)
`l1`, `m1`, `n1`, `o1`, `p1`, `r1`, `u1`, `kw1`, `x1`, `y1`, `z1`, `w1`

## Batch 5 (12 evals — unchanged baseline coverage)
`w4`, `ter1`, `al1`, `ar1`, `tg1`, `tg2`, `tg3`, `tg4`, `tg5`, `tg6`, `ag1`, `ag6`

## Batch 6 (12 evals — unchanged baseline coverage)
`ag7`, `ag6tr`, `lc1`, `lc1tr`, `kw2`, `kw2tr`, `ctx1`, `np3`, `np4`, `np5`, `np6` *(AG-OPT unconfirmed scratch variant)*, `np7`

## Batch 7 (5 evals — remaining unchanged baseline coverage)
`sub1`, `sub1r3`, `sub1ed`, `em1`, `em2`
