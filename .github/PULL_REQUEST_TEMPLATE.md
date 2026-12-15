## What changed

<!-- One or two lines. -->

## Type

- [ ] Data correction (spec, price, effort default, safety behaviour)
- [ ] Routing-rule change
- [ ] Docs / tooling only

## Checklist

- [ ] All checks in [`.github/workflows/checks.yml`](.github/workflows/checks.yml) pass locally (or CI is green).
- [ ] Goldens were refreshed with the derive script (`python scripts/derive_goldens.py`), not hand-edited.
- [ ] No hand-edited derived files (`evals/policy/routing_policy.json`, the badge table, `evals/routing/evals.json`) — they match the source of truth.
- [ ] Primary source cited for every new number (or the gap is marked unverified).
- [ ] `README.md` and `README.tr.md` (and the Turkish mirror) are in sync when visible facts changed.

## Notes

<!-- Anything reviewers should know. -->
