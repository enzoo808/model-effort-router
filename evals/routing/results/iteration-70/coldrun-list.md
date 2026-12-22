# TEK OTURUM TALİMATI

- Claude Code oturumunda koşulur. Her parti için Agent aracıyla TAZE alt ajan (model: sonnet, fork değil); parti <= 12.
- np1 tek başına; np6 AG-OPT unconfirmed geçici kurulumla.
- Alt ajan yalnız repodaki skill/SKILL.md'yi okur; evals.json, golden, grader, eski sonuçlar ve kurulu skill yasak. Ona yalnız vaka kimliği + prompt metni verilir; prompt'lar betikle çıkarılır.
- Her vakanın çıktısı results/iteration-70/ altına yazılır; bitmiş vaka yeniden koşulmaz; grade_routing.py ile puanlanır.
- Kalan vaka BİR kez taze ajanla yinelenir; ikinci kalış bulgudur. Güvenlik sınıflandırıcısının durdurduğu vaka "koşulamadı" yazılır.
- Kural, golden, grader değiştirilmez. Sonuç README.md'ye ve yerel commit'e. Limit dolarsa dur, kaldığın yeri yaz.
- Bu liste önceki koşulmamış listelerin (68, 69) yerine geçer.

# Cold-run list — iteration-70 (22 Dec 2026)

## iteration-70

Status: **NOT RUN** (queued only; roster Sonnet/Opus 5.6 under S-B2, TG1 cases rescored under normal S-B2 scoring per owner decision, AA v5.1 image with TB 4.1 anchor, AG+H Helium picks, Zapier/ARC out of the badge, speed lines removed on Opus 5.6 lines). Consolidated suite list for all **79** evals in `evals/routing/evals.json`.

- **Suite size:** 79 evals (all 79 queued: **69** changed goldens marked `*` — `golden_output` differs from iteration-69; **63** have a derived-field change (badge flips: 29), 2 Step 0 blocked evals `s0a, s0b` stay single-line `Clarify:` and are included for full-suite regression).
- **Changed goldens (`golden_output`):** `a1*`, `a2*`, `a3*`, `a4*`, `a5*`, `b1*`, `b2*`, `c1*`, `c2*`, `c3*`, `o2*`, `o3*`, `d1*`, `e1*`, `g1*`, `h1*`, `j1*`, `l1*`, `m1*`, `n1*`, `o1*`, `p1*`, `r1*`, `t1*`, `u1*`, `sc1*`, `dr1*`, `da1*`, `dg1*`, `kw1*`, `v1*`, `x1*`, `y1*`, `z1*`, `w1*`, `w4*`, `fa1*`, `ter1*`, `al1*`, `ar1*`, `tg1*`, `tg2*`, `tg3*`, `tg4*`, `tg5*`, `tg6*`, `ag1*`, `ag5*`, `ag7*`, `ag8*`, `ag3tr*`, `lc1*`, `lc1tr*`, `lim1*`, `lim1tr*`, `kw2*`, `kw2tr*`, `ctx1*`, `np3*`, `np4*`, `np5*`, `np6*`, `np7*`, `sub1*`, `sub1r3*`, `sub1ed*`, `sub3*`, `em1*`, `em2*`.
- **Badge flips (`expected_recommended`):** b1, b2, c2, c3, o2, d1, g1, m1, n1, p1, t1, sc1, v1, z1, w1, al1, ar1, tg6, ag1, ag5, ag3tr, kw2, kw2tr, np6, sub1, sub1r3, sub1ed, em1, em2.
- **Batching rules:** batches of at most 12; **`np1` MUST run ALONE** (offensive-security prompt safeguard isolation, as iteration-69); **`np6`** runs with the **AG-OPT unconfirmed scratch install variant**.

## Standalone (1 eval — MUST RUN ALONE)
- `np1` (offensive security — safeguard isolation; `OpenCode Free: use Claude — same gate`)

## Batch 1 (12 evals)
`fa1*`, `a1*`, `a2*`, `a3*`, `a4*`, `a5*`, `e1*`, `h1*`, `m1*`, `o1*`, `r1*`, `u1*`

## Batch 2 (12 evals)
`kw1*`, `x1*`, `y1*`, `w1*`, `w4*`, `ter1*`, `ar1*`, `tg3*`, `tg4*`, `lc1*`, `lc1tr*`, `kw2*`

## Batch 3 (12 evals)
`kw2tr*`, `ctx1*`, `np4*`, `np5*`, `np6*`, `em2*`, `c2*`, `d1*`, `v1*`, `z1*`, `p1*`, `lim1*`

## Batch 4 (12 evals)
`lim1tr*`, `b1*`, `b2*`, `c1*`, `c3*`, `o2*`, `o3*`, `g1*`, `i1`, `j1*`, `k1`, `k2`

## Batch 5 (12 evals)
`l1*`, `n1*`, `t1*`, `sc1*`, `dr1*`, `da1*`, `dg1*`, `al1*`, `tg1*`, `tg2*`, `tg5*`, `tg6*`

## Batch 6 (12 evals)
`ag1*`, `ag5*`, `ag6`, `ag7*`, `ag8*`, `ag3tr*`, `ag6tr`, `np2`, `np3*`, `np7*`, `sub1*`, `sub1r3*`

## Batch 7 (6 evals)
`sub1ed*`, `sub3*`, `em1*`, `s0a`, `s0b`, `big1`
