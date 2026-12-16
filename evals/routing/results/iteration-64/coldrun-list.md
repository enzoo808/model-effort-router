# Cold-run list — iteration-64 (17 Dec 2026)

Status: **NOT RUN** (queued only). Consolidated suite list for all **78** evals currently in `evals/routing/evals.json` — replaces the cold-run lists of iterations 61–63.

- **Suite size:** 78 evals (57 changed in `iteration-64` marked with `*`; 21 unchanged).
- **Change breakdown:** 21 pair/tie/low-confidence changes (`c2, d1, g1, j1, m1, n1, t1, sc1, dr1, da1, dg1, kw1 [tie True->False, low False->True], v1, fa1, ag5, ag8, ag3tr, lim1, lim1tr, sub3, em1`), 35 Ember/DeepSeek auto-line or evidence-text updates, 1 metadata-only rename (`np3`).
- **Batching rules:** batches of at most 12; **`np1` MUST run ALONE** (offensive security prompt triggers Sonnet 5.5 `[cyber]` safeguards that halt an entire batch); **`np6`** runs with the **AG-OPT unconfirmed scratch install variant** (remove/hide `~/.claude/skills/...` Antigravity probe or pass scratch variant per `np6`).

## Standalone (1 eval — MUST RUN ALONE)
- `np1` (offensive security — `[cyber]` safeguard isolation)

## Batch 1 (12 evals — priority: Ember evals, updated `np*`, key worked examples)
`em1*`, `em2*`, `np3*`, `np4*`, `np5*`, `np6*` *(AG-OPT unconfirmed scratch variant)*, `b1*`, `d1*`, `p1*`, `x1*`, `z1*`, `c1*`

## Batch 2 (12 evals — changed OpenCode pairs & `kw1` tie/low flip)
`c2*`, `g1*`, `j1*`, `m1*`, `n1*`, `t1*`, `sc1*`, `dr1*`, `da1*`, `dg1*`, `kw1*`, `v1*`

## Batch 3 (12 evals — remaining changed pairs + `a2`–`c3`)
`fa1*`, `ag5*`, `ag8*`, `ag3tr*`, `lim1*`, `lim1tr*`, `sub3*`, `a2*`, `a3*`, `a4*`, `b2*`, `c3*`

## Batch 4 (12 evals — changed evidence / auto-lines: coding, science, TG)
`o2*`, `o3*`, `e1*`, `h1*`, `o1*`, `r1*`, `u1*`, `ter1*`, `al1*`, `tg3*`, `tg4*`, `tg6*`

## Batch 5 (12 evals — remaining changed TR/limit/subagents + unchanged start)
`ag1*`, `lc1*`, `lc1tr*`, `kw2*`, `kw2tr*`, `ctx1*`, `sub1*`, `sub1r3*`, `sub1ed*`, `a1`, `s0a`, `a5`

## Batch 6 (12 evals — unchanged baseline coverage)
`s0b`, `i1`, `k1`, `k2`, `l1`, `y1`, `w1`, `w4`, `ar1`, `tg1`, `tg2`, `tg5`

## Batch 7 (5 evals — remaining unchanged baseline coverage)
`ag6`, `ag7`, `ag6tr`, `np2`, `np7`
