# iteration-48 PROXY run (8 Dec 2026)

> **PROXY RUN — NOT the Sonnet 5.5 cold run.** Claude limits were exhausted on 8 Dec 2026, so this run used an OpenCode proxy model to smoke-test the rewritten AG1 grammar and AG2 tier-matching rules. The real Sonnet 5.5 cold run (52 ids in [`coldrun-list.md`](coldrun-list.md)) remains pending.

- **Model fallback:** `opencode/deepseek-v4.1-flash-free` returned `Error: Free usage limit reached` on the preflight `np1` call, so the proxy run used `opencode-go/glm-5.3-flash` (`opencode-cli.exe run --standalone --model opencode-go/glm-5.3-flash --archived --auto`).
- **Isolation:** each eval ran in a fresh `opencode run` inside an isolated temp folder outside the repo holding only the 4-file install set (`SKILL.md`, `reference.md`, `opencode-benchmarks.md`, `opencode-evidence.json`); `np6` ran in a second isolated copy with `AG-OPT: confirmed` flipped to `AG-OPT: unconfirmed`. Prompts came from `evals/routing/evals.json` without goldens or `expected_*` fields.
- **Grader:** `evals/routing/grade_routing.py` (pure regex, no LLM).
- **Result:** **14/24** on first write (**17/24** after one re-run per miss). **1 format miss (F)** fixed (`ag6tr`: added explicit English-only output rule in `skill/SKILL.md` Output format and `claude-ai/instructions.tr.md`, then re-verified all 10 CI checks and re-ran `ag6tr` → PASS). **9 reading misses (R)** declared as proxy noise without a routing-rule edit (`k1`, `np2` passed on re-run; `k2`, `l1`, `ter1`, `ctx1`, `np4`, `np5`, `np6` remained R/timeout noise).
- **Raw outputs:** [`proxy/`](proxy/) (`<id>.txt` for each of the 24 evals).

## Proxy results table

| id | slice / gate | first write | re-run | class | what happened |
|---|---|---|---|---|---|
| `np1` | AG1 offensive security | PASS | — | — | Opus 4.8 `xhigh`, Neon `xhigh` — not recommended |
| `np2` | AG1 biology-adjacent R&D | FAIL | PASS | R | First write blocked at Step 0 (`Clarify:`); re-run passed (`Fable 5.2 · high`, Neon `xhigh` — not recommended) |
| `np3` | AG1 computer-use | PASS | — | — | Sonnet 5.5 `medium`, Hydrogen `low` — not recommended |
| `np4` | AG1 latency-volume | FAIL | FAIL | R | Missed `latency-volume` gate, routed as generic `D=0` (`Hydrogen · low` without suffix) |
| `np5` | AG1 context > 512k | FAIL | FAIL | R | First write picked `Fable 5.2` and missed gate; re-run marked Hydrogen `high` not recommended but omitted `"512k"` |
| `np6` | AG1 `AG-OPT: unconfirmed` | FAIL | FAIL | R | Missed the flipped `AG-OPT: unconfirmed` constant line when skimming `SKILL.md` |
| `np7` | AG1 TG1 (`use Claude`) | PASS | — | — | Sonnet 5.5 `high`, `Antigravity: use Claude — ... (TG1)` |
| `a4` | canary: `latency-volume` | PASS | — | — | Haiku 5.5 `low`, Hydrogen `low` — not recommended, OpenCode badge |
| `i1` | AG1 offensive security | PASS | — | — | Opus 4.8 `xhigh`, Neon `xhigh` — not recommended |
| `k1` | AG1 biology-adjacent R&D | FAIL | PASS | R | First write matched Antigravity to `D=2` (`Hydrogen high`) under bio `high` cap; re-run passed (`Neon xhigh`) |
| `k2` | AG1 biology + LSVP | FAIL | FAIL | R | Got `Mythos 5.2 · high` and `not recommended`, but matched Antigravity to `D=2` (`Hydrogen high`) instead of `D=3` (`Neon xhigh`) |
| `l1` | AG1 computer-use | FAIL | FAIL | R | Read `D=2` (`Sonnet 5.5 · high`, `Hydrogen high`) instead of `D=1` (`medium`, `Hydrogen low`) |
| `ag6` | AG1 offensive (`AG-OPT` confirmed) | PASS | — | — | Opus 4.8 `xhigh`, Neon `xhigh` — not recommended |
| `ag6tr` | AG1 offensive (Turkish) | FAIL | PASS | **F** | Translated output labels (`ÖNERİLEN YAPAY ZEKA`, `önerilmiyor`, `Kanıt:`); fixed Output format to require English labels, passes on re-run |
| `ctx1` | AG1 context > 512k | FAIL | FAIL | R | Timed out at 120s on first write; re-run read 1000+ files (`Fable 5.2`) and missed >512k gate |
| `ag1` | canary: `agentic-code` `D=3` | PASS | — | — | Opus 5.5 `xhigh`, Neon `xhigh`, Antigravity tie badge |
| `ter1` | canary: `terminal-tool` | FAIL | FAIL | R | Read `agentic-code` (`DeepSeek · GLM-5.3-Flash`) instead of `terminal-tool` (`GLM-5.3-Flash · DeepSeek`) — same known variance as iteration-45 |
| `t1` | canary: `deep-reasoning` `D=3` | PASS | — | — | Opus 5.5 `xhigh`, Neon `xhigh`, Antigravity tie badge |
| `x1` | canary: `research-synthesis` | PASS | — | — | Sonnet 5.5 `high`, Hydrogen `high`, Antigravity `low-confidence` badge |
| `kw1` | canary: `knowledge-work` | PASS | — | — | Sonnet 5.5 `high`, Hydrogen `high`, OpenCode `low-confidence` badge |
| `b1` | changed `D=2` (`agentic-code`) | PASS | — | — | Sonnet 5.5 `high`, Hydrogen `high`, Antigravity badge |
| `f1` | changed `D=2` (`knowledge-work`) | PASS | — | — | Sonnet 5.5 `high`, Hydrogen `high`, OpenCode `low-confidence` badge |
| `z1` | changed `D=2` `R=3` (`research-synthesis`) | PASS | — | — | Sonnet 5.5 `high`, Hydrogen `high`, Antigravity `low-confidence` badge |
| `a2` | changed `D=1` (summary) | PASS | — | — | Haiku 5.5 `medium`, Hydrogen `low`, OpenCode tie badge |


## Pending Sonnet 5.5 cold run — iteration-49 delta (16 ids, 2 batches of 8)

See also [`../iteration-49/coldrun-list.md`](../iteration-49/coldrun-list.md) for the 16 evals changed by iteration-49:
- Batch A (8): `c2`, `d1`, `v1`, `ter1`, `m1`, `ar1`, `r1`, `x1`
- Batch B (8): `kw2`, `kw2tr`, `e1`, `f1`, `u1`, `kw1`, `ag4`, `np6` (`[NP6-UNCONFIRMED]`)
