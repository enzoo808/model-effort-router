# iteration-58 cold-run list (9 evals in batches of 8)

Changed existing goldens (5 of 80):
- `lc1` (SUB1: `long-context`, D=2, R=1, W=2, C=3, read-only mapping)
- `lc1tr` (SUB1: Turkish mirror of `lc1`)
- `ctx1` (SUB1: `long-context`, D=2, R=1, W=2, C=3, read-only monorepo map)
- `np5` (SUB1: `long-context`, D=2, R=1, W=2, C=3, read-only dbt/SQL map)
- `j1` (SUB3: `opusplan` -> Antigravity `Orchestrator` suffix)

New evals (4, total 84):
- `sub1` (SUB1 positive: large-codebase map-then-edit on Sonnet 5.5)
- `sub1r3` (SUB1 negative at `R = 3`: irreversible map-then-edit)
- `sub1ed` (SUB1 negative: edit-only 20-file refactor with no read-only exploration phase)
- `sub3` (SUB3 positive: `opusplan` at `R = 2` -> `Orchestrator` suffix)

## Batches of 8

- **Batch 1 (8):** `lc1`, `lc1tr`, `ctx1`, `np5`, `j1`, `sub1`, `sub1r3`, `sub1ed`
- **Batch 2 (1):** `sub3`
