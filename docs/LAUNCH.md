# Launch plan

Honest framing first: stars come from a real, widespread pain solved cleanly plus
being seen at the right moment plus luck. You can control the first two. "Tens of
thousands" is top-0.1% territory for an individual dev tool; a good outcome for a
well-executed launch is hundreds to low thousands. Don't buy stars or run
mutual-star rings — it gets the repo flagged and kills its credibility.

The skill body and README are now English (ported 2 Sep 2026, eval re-run as
iteration-9). The remaining Turkish surface (`README.tr.md`,
`claude-ai/instructions.tr.md`, the `tests_rule` notes in
`evals.json`) is fine to leave — it reads as "originally built in Turkish, now
bilingual", which is a small credibility signal, not a barrier.

---

## Pre-launch checklist

- [ ] Repo is public, description set (see below), topics added
- [ ] `LICENSE` copyright line has your real name/handle
- [ ] `git config user.name` / `user.email` are the identity you want on commits
- [ ] README renders correctly on GitHub (tables, the code blocks)
- [ ] Social preview image set (Settings → General → Social preview) — even a
      plain card with the five-line output example converts well
- [ ] A 10-second asciinema/GIF of `/model-secici <task>` → five-line output,
      embedded near the top of the README
- [ ] `evals` run is green and the iteration folder is committed
- [ ] One "good first issue" open (e.g. "English port of SKILL.md §X")
- [ ] You're available for ~4 hours after posting to answer comments fast

## GitHub repo settings

**Description:**
> Routes a prompt to the best-fit model and effort on Claude, Antigravity (Google AI Pro), OpenCode Go and OpenCode Free: five-line answer, a capability-first RECOMMENDED AI badge, and optional subagent/Orchestrator hints, checked against independent benchmarks. It only routes; it never runs your task. Claude Code and claude.ai skill.

**Topics:** `ai-agent` `ai-agents` `anthropic` `claude` `claude-code` `developer-tools` `llm` `model-routing`
`prompt-engineering` `opencode` `skill` `skill-md` `skills` `antigravity` `benchmarks` `gemini`
`claude-code-skill` `claude-skills` `llm-router` `model-selection`

## Timing

Tuesday–Thursday, ~8–10am US Eastern (that's afternoon in TR). Avoid Fridays,
weekends, and major AI-news days (model launches, big keynotes) — you'll be
buried.

---

## Show HN

**Title:**
`Show HN: A skill that routes a task to the best-fit Claude, Antigravity or OpenCode model + effort`

**Body:**
> I kept reflexively running everything on the most expensive model, so I wrote
> a decision procedure that scores a task on four axes — risk, depth, breadth,
> context — and outputs which model and effort level to use on Claude,
> Antigravity, OpenCode Go and OpenCode Free, plus a capability-first ✅ RECOMMENDED AI badge
> decided on the task's own benchmarks. It doesn't run the task, it just routes it.
>
> The interesting design choice: risk *doesn't* raise the model tier, only the
> human-oversight note. Forcing risky work onto the flagship model, then walking
> it back with a second rule, is what made my earlier version collapse every
> prompt onto the same two models.
>
> It's sourced from the official docs, every uncertain claim is labelled, and
> there's a deterministic regression eval (cold agents read the rules fresh and
> route a fixed prompt set; a regex grader checks the output). Currently an 86-prompt set (last cold run: Opus 5.6 82/82, Sonnet 5.6 82/82, Haiku 5.5 48/86; a safety classifier stopped 4 prompts on the first two), plus separate no-LLM checks: policy sync, pool/badge-table checks, worked-example checks, README-facts consistency and generated-page checks (the old benchmark validator/compiler suite was removed upstream).
>
> Repo: <link>

Then a first comment from you with the concrete "here's what it does" example and
the honest limitations (English skill body with a Turkish README mirror, model-name/price data has a shelf
life, no open model has verified biology / offensive-security / computer-use evidence so the OpenCode arm punts to Claude there;
AA publishes no interval on its score rows (its Elo leaderboards do), so a Terminal-Bench lead for Sonnet 5.6 is a *lean*: since iteration-47 the badge is capability-first (Rule CF1): a clean lead needs ≥ 1.05× every rival on at least two agreeing anchors, a single unopposed anchor decides only at `R = 3` (`low-confidence`), at `D = 3` Rule TL1 bars arms below best / 1.5, and any tie goes OpenCode Free, OpenCode, Antigravity, Claude — that threshold is a policy choice, documented in SKILL.md, not hidden).

## r/ClaudeAI (and cross-post to r/LocalLLaMA, r/OpenAI)

**Title:**
`I built a skill that tells you which model + effort to use for a task (Claude + OpenCode Go + Gemini)`

**Body:**
> Short version: paste a task, it replies with five lines —
> `Claude: ✅ RECOMMENDED AI · Opus 5.6 · effort: low` / `Antigravity: Gemini Helium · effort: high` / `OpenCode: #1 Muse Ember 1.1 · effort: max · #2 Gemini 4 Argon · effort: high` / `OpenCode Free: Muse Ember 1.1 Free · effort: max` / `Evidence: …` — and doesn't
> run anything.
>
> It's built around one idea: the common mistake is reaching for the biggest
> model by reflex. It scores risk/depth/breadth/context, compares the best-fit
> model for the prompt on each arm — Claude, Antigravity, OpenCode Go, OpenCode Free — on
> independent benchmarks, and inside each arm picks the lowest-quota model ×
> effort that stays on the task's capability frontier. The ✅ RECOMMENDED AI
> badge goes to the line whose model works best for the prompt on the task's
> own benchmarks — never on price.
>
> Install is one PowerShell line for Claude Code, or a zip upload for claude.ai.
> MIT, sourced from the official docs, has a regression eval suite.
>
> Feedback and data corrections very welcome — model prices/specs age fast.
>
> <link>

## X / Bluesky thread

1. The common mistake is reaching for the biggest model by reflex.
   I built a router that picks the best-fit model + effort for the prompt instead. 🧵
2. Paste a task → it tells you the fit model + effort for Claude, Antigravity,
   OpenCode Go and OpenCode Free, plus the ✅ RECOMMENDED AI badge on the task's own benchmarks. It doesn't run the task.
   [GIF of the five-line output]
3. Design choice I'm happiest with: risk raises the *human-review note*, not the
   model tier. Forcing risky work onto the flagship and walking it back is what
   made v1 collapse every prompt onto the same 2 models.
4. Everything's sourced from the official docs, uncertain claims are labelled,
   and there's a deterministic eval suite — cold agents route a fixed prompt set,
   a regex grader checks it. 86 prompts in the set, and the benchmark evidence
   behind the rules has its own deterministic checks.
5. MIT. One-line install for Claude Code. A data correction with a primary
   source is the most useful first PR. <link>

---

## After posting

- Reply to every comment in the first few hours, especially corrections — "good
  catch, fixed in <commit>" builds more goodwill than the feature itself.
- If someone reports a wrong price / spec / effort default, fix it fast and
  thank them in the changelog. Model data ages; visible maintenance is the
  signal that keeps a repo alive.
- Add a `CHANGELOG.md` after the first few fixes land.
- Don't relaunch the same post if it flops. Improve, wait a month, try a
  different angle (e.g. after the English port).
