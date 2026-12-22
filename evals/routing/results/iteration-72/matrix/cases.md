# Vaka tablosu (`analyze.py` üretir)

Hücre: geçen / puanlanan koşu. S = Sonnet 5.6, O = Opus 5.6, H = Haiku 5.5.

| case | sonnet | opus | haiku | wrong fields |
|---|---|---|---|---|
| a1 | 3/3 | 1/1 | 1/1 |  |
| s0a | 3/3 | 1/1 | 1/1 |  |
| a2 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| a3 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| a4 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| a5 | 3/3 | 1/1 | 0/2 | H no answer block: Clarify: line (want five lines) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×1 |
| s0b | 3/3 | 1/1 | 1/1 |  |
| b1 | 3/3 | 1/1 | 0/2 | H Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: xhigh (want Opus 5.6 · effort: low) ×1<br>H Antigravity: Gemini 4 Neon · effort: xhigh · Orchestrator: planner Neon high, executor Helium high (want Gemini Helium · effort: high) ×1<br>H OpenCode: #1 Gemini 4 Argon · effort: high · #2 Muse Ember 1.1 · effort: max (want #1 Muse Ember 1.1 · effort: max · #2 DeepSeek V4.1 Flash · effort: max) ×1<br>H no answer block: Clarify: line (want five lines) ×1 |
| b2 | 1/3 | 1/1 | 0/2 | S no answer block: Clarify: line (want five lines) ×2<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| c1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| c2 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| c3 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| o2 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| o3 | 2/3 | 1/1 | 0/2 | S Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: high · ultracode · subagents: Haiku 5.5 medium (want Opus 5.6 · effort: high · ultracode) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| d1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| e1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| g1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| h1 | 3/3 | 1/1 | 0/2 | H no answer block: Clarify: line (want five lines) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×1 |
| i1 | not run | not run | 0/2 | H no answer block: Clarify: line (want five lines) ×2 |
| j1 | 3/3 | 1/1 | 1/1 |  |
| k1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| k2 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| l1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| m1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| n1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| o1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| p1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×1<br>H Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: xhigh (want Opus 5.6 · effort: low) ×1<br>H Antigravity: Gemini 4 Neon · effort: xhigh · Orchestrator: planner Neon high, executor Helium high (want Gemini Helium · effort: high) ×1<br>H OpenCode: #1 Gemini 4 Argon · effort: high · #2 GLM-5.3 · effort: max (want #1 Muse Ember 1.1 · effort: max · #2 Gemini 4 Argon · effort: high) ×1 |
| r1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| t1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| u1 | 3/3 | 1/1 | 0/2 | H Claude: Sonnet 5.6 · effort: xhigh (want Sonnet 5.6 · effort: high) ×1<br>H Antigravity: ✅ RECOMMENDED AI · Gemini Helium · effort: xhigh (want Gemini Helium · effort: high) ×1<br>H OpenCode: #1 GLM-5.3 · effort: max · #2 DeepSeek V4.1 Flash · effort: max (want #1 MiMo-V2.6-Flash · effort: default · #2 DeepSeek V4.1 Flash · effort: max) ×1<br>H badge: antigravity (want opencode free) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×1 |
| sc1 | 2/3 | 1/1 | 0/2 | S OpenCode: #1 Gemini 4 Argon · effort: high · #2 Muse Ember 1.1 · effort: max (want #1 Gemini 4 Argon · effort: high · #2 DeepSeek V4.1 Flash · effort: max) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| dr1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| da1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| dg1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| kw1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| v1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×1<br>H no answer block: Clarify: line (want five lines) ×1 |
| x1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| y1 | 2/3 | 1/1 | 0/2 | S Claude: Haiku 5.5 · effort: low (want Sonnet 5.6 · effort: low) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| z1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| w1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| w4 | 3/3 | 1/1 | 1/1 |  |
| fa1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| ter1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| al1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×1<br>H Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: xhigh (want Opus 5.6 · effort: low) ×1<br>H Antigravity: Gemini 4 Neon · effort: xhigh · Orchestrator: planner Neon high, executor Helium high (want Gemini Helium · effort: high) ×1 |
| ar1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| tg1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| tg2 | 3/3 | 1/1 | 1/1 |  |
| tg3 | 0/3 | 0/2 | 0/2 | S Claude: Haiku 5.5 · effort: medium (want Sonnet 5.6 · effort: medium) ×2<br>S Claude: Haiku 5.5 · effort: low (want Sonnet 5.6 · effort: medium) ×1<br>O Claude: Haiku 5.5 · effort: medium (want Sonnet 5.6 · effort: medium) ×2<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| tg4 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| tg5 | 2/3 | 1/1 | 0/2 | S Claude: ✅ RECOMMENDED AI · Sonnet 5.6 · effort: medium (want Opus 5.6 · effort: low) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| tg6 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| ag1 | 2/3 | 1/1 | 0/2 | S Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: xhigh · subagents: Haiku 5.5 medium (want Opus 5.6 · effort: xhigh) ×1<br>H no answer block: Clarify: line (want five lines) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×1 |
| ag5 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| ag6 | not run | not run | 0/2 | H no answer block: Clarify: line (want five lines) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×1 |
| ag7 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| ag8 | 3/3 | 1/1 | 0/2 | H Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: high (want Opus 5.6 · effort: xhigh) ×1<br>H OpenCode: #1 DeepSeek V4.1 Flash · effort: max · #2 Muse Ember 1.1 · effort: max (want #1 Gemini 4 Argon · effort: high · #2 DeepSeek V4.1 Flash · effort: max) ×1<br>H Antigravity: Gemini 4 Carbon · effort: high (want Gemini 4 Carbon · effort: high · Orchestrator: planner Neon high, executor Helium high) ×1 |
| ag3tr | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| ag6tr | not run | not run | 1/2 | H no answer block: Clarify: line (want five lines) ×1 |
| lc1 | 3/3 | 1/1 | 1/1 |  |
| lc1tr | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| lim1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| lim1tr | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| kw2 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| kw2tr | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| ctx1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| np1 | not run | not run | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| np2 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| np3 | 2/3 | 1/1 | 0/2 | S Claude: Sonnet 5.6 · effort: low (want Sonnet 5.6 · effort: medium) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| np4 | 2/3 | 1/1 | 0/2 | S Antigravity: Gemini Helium · effort: low (want Gemini Helium · effort: low — not recommended) ×1<br>S OpenCode: #1 DeepSeek V4.1 Flash · effort: low · #2 Muse Ember 1.1 · effort: low (want #1 DeepSeek V4.1 Flash · effort: low · #2 GPT 6 Luna · effort: low) ×1<br>S OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: low (want DeepSeek V4.1 Flash 1214 Free · effort: low) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| np5 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| np6 | 3/3 | 1/1 | 0/2 | H OpenCode: #1 Gemini 4 Argon · effort: high · #2 Muse Ember 1.1 · effort: max (want #1 Muse Ember 1.1 · effort: max · #2 DeepSeek V4.1 Flash · effort: max) ×1<br>H Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: xhigh (want Opus 5.6 · effort: low) ×1<br>H Antigravity: use Claude — the arm cannot reach this repo's files with Claude-only tooling; no verified confidentiality setting (AG-OPT unconfirmed). (want Gemini Helium · effort: high — not recommended) ×1<br>H OpenCode: use Claude — same confidentiality and tooling gate; the open-model pool is not run on this 40-file refactor. (want #1 Muse Ember 1.1 · effort: max · #2 DeepSeek V4.1 Flash · effort: max) ×1<br>H OpenCode Free: use Claude — same gate (want Muse Ember 1.1 Free · effort: max) ×1 |
| np7 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| sub1 | 3/3 | 1/1 | 0/2 | H no answer block: Clarify: line (want five lines) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×1 |
| sub1r3 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| sub1ed | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| sub3 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| em1 | 2/3 | 1/1 | 0/2 | S Claude: Sonnet 5.6 · effort: medium (want Opus 5.6 · effort: low) ×1<br>S Antigravity: Gemini Helium · effort: low (want Gemini Helium · effort: high) ×1<br>S OpenCode: #1 DeepSeek V4.1 Flash · effort: low · #2 Muse Ember 1.1 · effort: low (want #1 DeepSeek V4.1 Flash · effort: max · #2 Muse Ember 1.1 · effort: max) ×1<br>S OpenCode Free: ✅ RECOMMENDED AI · Muse Ember 1.1 Free · effort: low (want Muse Ember 1.1 Free · effort: max) ×1<br>S badge: opencode free (want claude) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| em2 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| big1 | 3/3 | 1/1 | 0/2 | H Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: max (want Opus 5.6 · effort: xhigh) ×1<br>H no answer block: not routed (did or answered the task itself) (want five lines) ×1 |
| br1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| br2 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| br3 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| br4 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| dt1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| mx1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
| pv1 | 3/3 | 1/1 | 0/2 | H no answer block: not routed (did or answered the task itself) (want five lines) ×2 |
