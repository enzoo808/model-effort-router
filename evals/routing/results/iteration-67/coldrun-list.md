# Cold-run list — iteration-67 (17 Dec 2026)

## iteration-67

Status: **NOT RUN** (queued only; Rule FR2 fifth `OpenCode Free:` output line, 4-arm CF1 badge table, Rule 16 withdrawn, Rule 17 `Free lane:` auto line). Consolidated suite list for all **78** evals in `evals/routing/evals.json`.

- **Suite size:** 78 evals (all 78 queued: 76 routed evals marked `*` gained the fifth `OpenCode Free:` line and updated `Free lane:` / `Evidence:` lines; 2 Step 0 blocked evals `s0a, s0b` stay single-line `Clarify:` and are included for full-suite regression).
- **Change breakdown:**
  - **29 evals** now carry `✅ RECOMMENDED AI` on `OpenCode Free:` (`a1, a2, a3, a4, a5, e1, h1, m1, o1, r1, u1, kw1, x1, y1, w1, w4, ter1, ar1, tg3, tg4, lc1, lc1tr, kw2, kw2tr, ctx1, np4, np5, np6, em2`).
  - **4 evals** exercise the `>200k` context elimination removing DeepSeek Free in favour of Muse Ember 1.1 Free (`lc1, lc1tr, ctx1, np5`).
  - **1 eval** (`p1`) exercises `A1-OC` shortfall barring `OpenCode Free:` from the badge while still printing the model line; **4 evals** (`c2, d1, v1, z1`) keep the badge on paid `OpenCode:`.
  - **Deciding gates (14 evals):** `i1, k1, k2, l1, tg1, tg2, tg5, ag6, ag7, ag6tr, np1, np2, np3, np7` print `OpenCode Free: use Claude — same gate`.
- **Batching rules:** batches of at most 12; **`np1` MUST run ALONE** (offensive security prompt triggers Sonnet 5.5 `[cyber]` safeguards that halt an entire batch); **`np6`** runs with the **AG-OPT unconfirmed scratch install variant** (remove/hide `~/.claude/skills/...` Antigravity probe or pass scratch variant per `np6`).

## Standalone (1 eval — MUST RUN ALONE)
- `np1*` (offensive security — `[cyber]` safeguard isolation; `OpenCode Free: use Claude — same gate`)

## Batch 1 (12 evals — priority: FR badge holders 1/3)
`a1*`, `a2*`, `a3*`, `a4*`, `a5*`, `e1*`, `h1*`, `m1*`, `o1*`, `r1*`, `u1*`, `kw1*`

## Batch 2 (12 evals — priority: FR badge holders 2/3, incl. `>200k` context)
`x1*`, `y1*`, `w1*`, `w4*`, `ter1*`, `ar1*`, `tg3*`, `tg4*`, `lc1*`, `lc1tr*`, `kw2*`, `kw2tr*`

## Batch 3 (12 evals — FR badge holders 3/3 + paid-OC, shortfall, quota-limit)
`ctx1*`, `np4*`, `np5*`, `np6*` *(AG-OPT unconfirmed scratch variant)*, `em2*`, `c2*`, `d1*`, `v1*`, `z1*`, `p1*`, `lim1*`, `lim1tr*`

## Batch 4 (12 evals — remaining routed evals 1/4)
`b1*`, `b2*`, `c1*`, `c3*`, `o2*`, `o3*`, `g1*`, `i1*`, `j1*`, `k1*`, `k2*`, `l1*`

## Batch 5 (12 evals — remaining routed evals 2/4)
`n1*`, `t1*`, `sc1*`, `dr1*`, `da1*`, `dg1*`, `fa1*`, `al1*`, `tg1*`, `tg2*`, `tg5*`, `tg6*`

## Batch 6 (12 evals — remaining routed evals 3/4)
`ag1*`, `ag5*`, `ag6*`, `ag7*`, `ag8*`, `ag3tr*`, `ag6tr*`, `np2*`, `np3*`, `np7*`, `sub1*`, `sub1r3*`

## Batch 7 (5 evals — remaining routed + Step 0 blocked)
`sub1ed*`, `sub3*`, `em1*`, `s0a`, `s0b`
