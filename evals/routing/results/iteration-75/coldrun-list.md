# Cold-run list — iteration-75 (24 Dec 2026)

Status: **RUN** on 29 Dec 2026 on the iteration-76 policy (Sonnet 5.6 and Opus 5.6, 3 runs per case): Opus 7/7 cases,
Sonnet 6/7; `y1` fails on Sonnet (0/3). Results: [`../iteration-76/README.md`](../iteration-76/README.md).

Why these cases: iteration-75 changed no golden, badge cell or pair output, but it changed rule text
these cases exercise — Muse Spark 1.3 Contributor leaves the pool (Step 1 confidential gate and
Rule NC1 rewritten, Step 7 rule 9 withdrawn), Step 5 leaves the VR1 candidate set (tier P), which
renormalises the `research-synthesis` right column (`#2` GLM-5.3 → GLM-5.3-Flash), and FR2 gains the
Ember Free region/retention/modality notes. Run each case with a fresh agent that reads only the
current `skill/SKILL.md` (never `evals.json`, goldens, the grader or old results), then grade with
`evals/routing/grade_routing.py`. Expected outputs are unchanged from iteration-73.

## Queue (7 evals, one batch of at most 12)

- `u1` — confidential default; Spark training gate removed from the pool (must not be emitted; no data-policy line).
- `ag1` — company-confidential with shipped `AG-OPT: confirmed`; NC1 text changed (AG-OPT part retained).
- `np6` — run with the scratch `AG-OPT: unconfirmed` install variant (NC1 still lifts the Antigravity block only when the user says the work is non-confidential).
- `z1` — `research-synthesis` at R=3 (right column changed; GM1 Argon `#1`, former `#1` stays `#2`).
- `x1` — `research-synthesis` at D=2 (left column; hallucination gate unchanged, derivation renormalised).
- `y1` — `research-synthesis` at D=0 (left column; DeepSeek gated out of the Flash pair).
- `r1` — image input; FR2's Ember Free modality note is now verified (pick unchanged).

Unaffected and not queued: the other 79 evals — their goldens, pairs, badge cells and rule paths are
identical under iteration-75 (verified by `derive_goldens.py --check` / `--check-pairs`).
