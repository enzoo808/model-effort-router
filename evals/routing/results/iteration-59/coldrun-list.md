# iteration-59 cold-run list (22 evals in batches of 8)

Changed goldens (22 of 84, `scripts/derive_goldens.py`):
- Pair moves (D3 Arena cost refresh, D1/D2 values incl. ARC anchor rows): `c2`, `d1`, `g1`, `t1`, `sc1`, `sc2`, `dr1`, `da1`, `dg1`, `kw1`, `v1`, `w2`, `ag3`, `ag5`, `ag3tr`, `lc1`, `lc1tr`, `kw2`, `kw2tr`, `sub1r3`
- Evidence wording only (`lim1`, `lim1tr`: ARC-AGI-2 added to the Claude-line agreeing anchors)

## Batches of 8

- **Batch 1 (8):** `c2`, `d1`, `g1`, `t1`, `sc1`, `sc2`, `dr1`, `da1`
- **Batch 2 (8):** `dg1`, `kw1`, `v1`, `w2`, `ag3`, `ag5`, `ag3tr`, `lc1`
- **Batch 3 (6):** `lc1tr`, `lim1`, `lim1tr`, `kw2`, `kw2tr`, `sub1r3`

Cold run (15 Dec 2026, fresh Claude Sonnet 5.5 agents, one consolidated run that replaces the pending lists of iterations 48, 49, 50, 51, 55, 58 and 59): 73 of 84 evals ran; the 11 ids of batch b3 (`np1`, `np2`, `np3`, `np4`, `np5`, `np7`, `m1`, `w1`, `ar1`, `sub1ed`, `ag7`) did not run because Sonnet 5.5's safeguards stopped that agent before it wrote any output. First write: 0/73 under `grade_routing.py` as shipped, because every output wraps the answer in the one code block OUT1 asks for and the grader rejects the fence line (grader defect, class C; see `grading.json`). Fence-tolerant diagnostic (a copy of the grader outside the repo that ignores bare fence lines; `grading-fence-tolerant.json`): 60/73 first write, 62/73 after one re-run (`rerun/`; `a5` and `c1` passed). Misses: B `a5`, `c1`; C `j1`, `fa1`, `ag8`, `lim1`, `lim1tr`, `sub3` (expected OpenCode pair `Hy4 · DeepSeek` where `SKILL.md` and `derive_opencode_rows.py` derive `DeepSeek · Hy4`), `w4` (grader wants a lead, not `tie`, in Evidence); A `k1`, `k2` (D of a biology pipeline: AG2 pick Hydrogen high vs Neon xhigh), `p1` (D of a redo after a shortfall), `ctx1` (the AG1 512k clause and SUB1 were missed twice). OUT1 text outside the answer lines: 0 files (the fence only). Invalid model ids: 0. No policy, grader or eval file was changed by this run.
