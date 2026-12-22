#!/usr/bin/env python3
"""Build docs/gallery.html from evals/routing/evals.json.

    python scripts/build_gallery_page.py          # write docs/gallery.html
    python scripts/build_gallery_page.py --check  # fail if docs/gallery.html is stale

Self-contained static HTML (inline CSS, no external requests, no CDN or web fonts).
Output is deterministic: evals.json order, html.escape everywhere, no timestamps,
UTF-8 without BOM, LF line endings. Stdlib only.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

EVALS = ROOT / "evals" / "routing" / "evals.json"
POLICY = ROOT / "evals" / "policy" / "routing_policy.json"
OUT = ROOT / "docs" / "gallery.html"

ARM_LABELS = {
    "opencode free": ("fr", "OpenCode Free", "FR"),
    "antigravity": ("ag", "Antigravity", "AG"),
    "opencode": ("oc", "OpenCode", "OC"),
    "claude": ("cl", "Claude", "CL"),
}

LINE_PREFIX_CLASS = (
    ("Claude:", "c-claude"),
    ("Antigravity:", "c-amber"),
    ("OpenCode Free:", "c-green"),
    ("OpenCode:", "c-green"),
    ("Evidence:", "c-blue"),
    ("Clarify:", "c-blue"),
)


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def is_clarify(ev: dict) -> bool:
    return ev.get("golden_output", "").startswith("Clarify:")


def is_blocked(ev: dict) -> bool:
    out = ev.get("golden_output", "")
    return (
        is_clarify(ev)
        or "not recommended" in out
        or "none usable" in out
        or "use Claude" in out
    )


def format_golden_output(text: str) -> str:
    rendered_lines: list[str] = []
    for raw_line in text.splitlines():
        has_rec = "✅ RECOMMENDED AI" in raw_line
        matched_prefix = next(
            ((p, cls) for p, cls in LINE_PREFIX_CLASS if raw_line.startswith(p)),
            None,
        )
        if matched_prefix:
            prefix, cls = matched_prefix
            rest = raw_line[len(prefix):]
            rest_html = esc(rest)
            if has_rec:
                rest_html = rest_html.replace(
                    esc("✅ RECOMMENDED AI"),
                    '<span class="rec">✅ RECOMMENDED AI</span>',
                    1,
                )
            line_html = f'<span class="{cls}">{esc(prefix)}</span>{rest_html}'
        else:
            line_html = esc(raw_line)
            if has_rec:
                line_html = line_html.replace(
                    esc("✅ RECOMMENDED AI"),
                    '<span class="rec">✅ RECOMMENDED AI</span>',
                    1,
                )
        if has_rec:
            rendered_lines.append(f'<span class="rec-line">{line_html}</span>')
        else:
            rendered_lines.append(line_html)
    return "\n".join(rendered_lines)


def prompt_preview(prompt: str, limit: int = 96) -> str:
    one_line = " ".join(prompt.split())
    if len(one_line) <= limit:
        return one_line
    return one_line[: limit - 1].rstrip() + "…"


def build() -> tuple[str, int]:
    data = json.loads(EVALS.read_text(encoding="utf-8"))
    evals: list[dict] = data["evals"]
    policy = json.loads(POLICY.read_text(encoding="utf-8"))
    policy_version = policy["policy_version"]

    total = len(evals)
    arm_counts: Counter[str] = Counter()
    clarify_count = 0
    gate_count = 0
    blocked_count = 0

    first_anchor: dict[str, str] = {}

    for ev in evals:
        rec = ev.get("expected_recommended")
        arm_code = ARM_LABELS[rec][0] if rec in ARM_LABELS else "clarify"
        if rec in ARM_LABELS:
            arm_counts[arm_code] += 1
        if is_clarify(ev):
            clarify_count += 1
        gate = (ev.get("cf1") or {}).get("gate")
        if gate:
            gate_count += 1
        blocked = is_blocked(ev)
        if blocked:
            blocked_count += 1

        if rec in ARM_LABELS and f"group-{arm_code}" not in first_anchor:
            first_anchor[f"group-{arm_code}"] = ev["id"]
        if gate and "group-gates" not in first_anchor:
            first_anchor["group-gates"] = ev["id"]
        if blocked and "group-blocked" not in first_anchor:
            first_anchor["group-blocked"] = ev["id"]

    # Reverse map from eval id to group anchor ids placed on that card.
    anchors_for_id: dict[str, list[str]] = {}
    for group_id, eid in first_anchor.items():
        anchors_for_id.setdefault(eid, []).append(group_id)

    jump_items = [
        ("group-fr", f"OpenCode Free ({arm_counts['fr']})"),
        ("group-ag", f"Antigravity ({arm_counts['ag']})"),
        ("group-oc", f"OpenCode ({arm_counts['oc']})"),
        ("group-cl", f"Claude ({arm_counts['cl']})"),
        ("group-gates", f"Gates ({gate_count})"),
        ("group-blocked", f"Blocked &amp; Clarify ({blocked_count})"),
    ]
    jump_links_html = "\n        ".join(
        f'<li><a href="#{esc(gid)}">{label}</a></li>'
        for gid, label in jump_items
        if gid in first_anchor
    )

    filter_buttons_html = "\n      ".join(
        [
            f'<button type="button" class="filter-btn is-active" data-filter="all">All ({total})</button>',
            f'<button type="button" class="filter-btn" data-filter="fr">OpenCode Free ({arm_counts["fr"]})</button>',
            f'<button type="button" class="filter-btn" data-filter="ag">Antigravity ({arm_counts["ag"]})</button>',
            f'<button type="button" class="filter-btn" data-filter="oc">OpenCode ({arm_counts["oc"]})</button>',
            f'<button type="button" class="filter-btn" data-filter="cl">Claude ({arm_counts["cl"]})</button>',
            f'<button type="button" class="filter-btn" data-filter="gate">Gates ({gate_count})</button>',
            f'<button type="button" class="filter-btn" data-filter="blocked">Blocked &amp; Clarify ({blocked_count})</button>',
        ]
    )

    cards_html: list[str] = []
    for ev in evals:
        eid = ev["id"]
        prompt = ev["prompt"]
        golden = ev["golden_output"]
        tests_rule = ev.get("tests_rule", "")
        rec = ev.get("expected_recommended")
        gate = (ev.get("cf1") or {}).get("gate")
        clarify = is_clarify(ev)
        blocked = is_blocked(ev)

        if rec in ARM_LABELS:
            arm_code, arm_name, short_arm = ARM_LABELS[rec]
        else:
            arm_code, arm_name, short_arm = ("clarify", "Clarify", "Clarify")

        extra_anchors = "".join(
            f'<span id="{esc(gid)}" class="group-anchor" aria-hidden="true"></span>'
            for gid in anchors_for_id.get(eid, [])
        )

        chips = [f'<span class="chip chip-{esc(arm_code)}">{esc(short_arm)} · {esc(arm_name)}</span>']
        if clarify:
            chips.append('<span class="chip chip-muted">Step 0 Clarify</span>')
        if gate:
            chips.append(f'<span class="chip chip-gate">gate: {esc(gate)}</span>')
        elif blocked and not clarify:
            chips.append('<span class="chip chip-muted">arm blocked</span>')

        if len(prompt) > 220:
            prompt_block = (
                f'<details class="prompt-details">'
                f'<summary>Prompt ({len(prompt)} chars): {esc(prompt_preview(prompt, 120))}</summary>'
                f'<p class="card-prompt">{esc(prompt)}</p>'
                f'</details>'
            )
        else:
            prompt_block = f'<p class="card-prompt"><strong>Prompt:</strong> {esc(prompt)}</p>'

        golden_block = f'<pre class="golden"><code>{format_golden_output(golden)}</code></pre>'
        tests_block = f'<p class="tests-rule"><strong>What this tests:</strong> {esc(tests_rule)}</p>'

        cards_html.append(
            f'<article class="g-card" id="eval-{esc(eid)}" '
            f'data-eval-id="{esc(eid)}" data-arm="{esc(arm_code)}" '
            f'data-gate="{"1" if gate else "0"}" data-blocked="{"1" if blocked else "0"}">'
            f'{extra_anchors}'
            f'<details class="card-details">'
            f'<summary class="card-summary">'
            f'<span class="sum-top"><code class="eval-id">{esc(eid)}</code> {" ".join(chips)}</span>'
            f'<span class="sum-preview">{esc(prompt_preview(prompt))}</span>'
            f'</summary>'
            f'<div class="card-body">'
            f'{prompt_block}'
            f'{golden_block}'
            f'{tests_block}'
            f'</div>'
            f'</details>'
            f'</article>'
        )

    css = """/* Self-contained tokens matching docs/assets/site.css and docs/assets/DESIGN.md */
:root,
:root[data-theme="light"] {
  color-scheme: light;
  --bg: #ffffff;
  --surface: #f6f8fa;
  --code: #ffffff;
  --text: #1f2328;
  --muted: #57606a;
  --border: #6e7781;
  --claude: #6e40c9;
  --amber: #9a6700;
  --green: #1a7f37;
  --accent: #0969da;
  --badge-bg: #0969da;
  --badge-text: #ffffff;
  --rec-bg: rgba(9, 105, 218, 0.08);
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace;
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --bg: #0d1117;
    --surface: #161b22;
    --code: #010409;
    --text: #e6edf3;
    --muted: #8b949e;
    --border: #6e7681;
    --claude: #d2a8ff;
    --amber: #e3b341;
    --green: #3fb950;
    --accent: #58a6ff;
    --badge-bg: #58a6ff;
    --badge-text: #0d1117;
    --rec-bg: rgba(88, 166, 255, 0.14);
  }
}

:root[data-theme="dark"] {
  color-scheme: dark;
  --bg: #0d1117;
  --surface: #161b22;
  --code: #010409;
  --text: #e6edf3;
  --muted: #8b949e;
  --border: #6e7681;
  --claude: #d2a8ff;
  --amber: #e3b341;
  --green: #3fb950;
  --accent: #58a6ff;
  --badge-bg: #58a6ff;
  --badge-text: #0d1117;
  --rec-bg: rgba(88, 166, 255, 0.14);
}

*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: var(--sans);
  font-size: 16px;
  line-height: 1.6;
}
a { color: var(--accent); text-decoration-thickness: 1px; text-underline-offset: 2px; }
a:hover { text-decoration-thickness: 2px; }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 4px; }
pre, code { font-family: var(--mono); }

.skip-link {
  position: absolute;
  left: 16px;
  top: -80px;
  z-index: 10;
  padding: 10px 16px;
  border-radius: 6px;
  background: var(--badge-bg);
  color: var(--badge-text);
  font-weight: 700;
  text-decoration: none;
}
.skip-link:focus { top: 12px; }

.wrap { width: 100%; max-width: 1120px; margin: 0 auto; padding: 0 24px; }

.site-header { border-bottom: 1px solid var(--border); background: var(--bg); }
.header-inner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px 24px;
  padding-top: 10px;
  padding-bottom: 10px;
}
.brand {
  color: var(--text);
  font-weight: 700;
  font-size: 18px;
  letter-spacing: -0.01em;
  text-decoration: none;
  white-space: nowrap;
}
.brand span { color: var(--accent); }
.site-nav ul {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0 4px;
  margin: 0;
  padding: 0;
  list-style: none;
}
.site-nav a {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 0 8px;
  color: var(--muted);
  font-size: 14px;
  font-weight: 600;
  text-decoration: none;
}
.site-nav a:hover, .site-nav a[aria-current="page"] { color: var(--text); }

.gallery-page { padding: 40px 0 56px; }
.eyebrow {
  margin: 0 0 12px;
  color: var(--muted);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}
h1 { font-size: clamp(30px, 4.2vw, 44px); line-height: 1.2; letter-spacing: -0.015em; margin: 0; }
h2 { font-size: 22px; line-height: 1.25; margin: 0; }
.lede { margin: 14px 0 0; color: var(--muted); font-size: 18px; max-width: 78ch; }

.summary-strip {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 10px;
  margin: 24px 0 0;
  padding: 0;
  list-style: none;
}
.summary-strip li {
  padding: 12px 14px;
  border: 1px solid var(--border);
  border-radius: 10px;
  background: var(--surface);
}
.summary-strip .k-num { display: block; font-size: 22px; font-weight: 700; line-height: 1.2; }
.summary-strip .k-lbl { display: block; margin-top: 2px; color: var(--muted); font-size: 13px; }

.jump-nav {
  margin-top: 20px;
  padding: 14px 16px;
  border: 1px solid var(--border);
  border-radius: 10px;
  background: var(--surface);
}
.jump-nav-title { font-size: 13px; font-weight: 700; color: var(--muted); text-transform: uppercase; letter-spacing: 0.06em; margin: 0 0 8px; }
.jump-nav ul {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 16px;
  margin: 0;
  padding: 0;
  list-style: none;
}
.jump-nav a {
  display: inline-flex;
  align-items: center;
  min-height: 36px;
  font-size: 14px;
  font-weight: 600;
}

.controls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-top: 20px;
}
.filter-bar { display: flex; flex-wrap: wrap; gap: 8px; }
.filter-btn, .toggle-btn {
  cursor: pointer;
  min-height: 40px;
  padding: 6px 12px;
  border: 1px solid var(--border);
  border-radius: 999px;
  background: var(--surface);
  color: var(--text);
  font-family: var(--sans);
  font-size: 13px;
  font-weight: 600;
}
.filter-btn.is-active {
  border-color: var(--badge-bg);
  background: var(--badge-bg);
  color: var(--badge-text);
}
.filter-status { color: var(--muted); font-size: 14px; margin: 12px 0 0; }

.cards {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-top: 16px;
}
.g-card { position: relative; }
.g-card[hidden] { display: none; }
.group-anchor { position: relative; top: -12px; }

.card-details {
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--surface);
}
.card-summary {
  cursor: pointer;
  padding: 14px 16px;
  min-height: 44px;
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.card-summary::-webkit-details-marker { display: none; }
.card-details[open] > .card-summary { border-bottom: 1px solid var(--border); }
.sum-top { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.eval-id {
  padding: 2px 7px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background: var(--code);
  font-size: 13px;
  font-weight: 700;
}
.sum-preview { color: var(--muted); font-size: 14px; font-weight: 400; }

.chip {
  display: inline-block;
  padding: 2px 8px;
  border: 1px solid var(--border);
  border-radius: 999px;
  background: var(--bg);
  font-size: 12px;
  font-weight: 700;
}
.chip-fr, .chip-oc { color: var(--green); }
.chip-ag { color: var(--amber); }
.chip-cl { color: var(--claude); }
.chip-clarify, .chip-muted { color: var(--muted); }
.chip-gate { color: var(--accent); }

.card-body { padding: 14px 16px 16px; display: flex; flex-direction: column; gap: 12px; }
.card-prompt { margin: 0; font-size: 15px; color: var(--text); overflow-wrap: anywhere; }
.prompt-details {
  border: 1px solid var(--border);
  border-radius: 8px;
  background: var(--bg);
  padding: 10px 12px;
}
.prompt-details > summary {
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  color: var(--muted);
  min-height: 36px;
  display: list-item;
}
.prompt-details[open] > summary { margin-bottom: 8px; }

pre.golden {
  margin: 0;
  padding: 12px 14px;
  border: 1px solid var(--border);
  border-radius: 10px;
  background: var(--code);
  color: var(--text);
  font-size: 13px;
  line-height: 1.6;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  overflow-x: auto;
}
.c-claude { color: var(--claude); font-weight: 700; }
.c-amber { color: var(--amber); font-weight: 700; }
.c-green { color: var(--green); font-weight: 700; }
.c-blue { color: var(--accent); font-weight: 700; }

.rec-line {
  display: block;
  margin: 2px -8px;
  padding: 2px 8px;
  border-left: 3px solid var(--accent);
  border-radius: 4px;
  background: var(--rec-bg);
}
.rec {
  display: inline-block;
  padding: 1px 7px;
  border-radius: 4px;
  background: var(--badge-bg);
  color: var(--badge-text);
  font-weight: 700;
}
.tests-rule { margin: 0; color: var(--muted); font-size: 14px; overflow-wrap: anywhere; }
.tests-rule strong { color: var(--text); }

.site-footer {
  border-top: 1px solid var(--border);
  padding: 32px 0 40px;
  color: var(--muted);
  font-size: 14px;
}
.footer-grid { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px 32px; }
.footer-links { display: flex; flex-wrap: wrap; gap: 8px 18px; margin: 0; padding: 0; list-style: none; }
.footer-links a { display: inline-flex; align-items: center; min-height: 36px; }

@media (max-width: 520px) {
  .wrap { padding: 0 16px; }
  .header-inner { align-items: flex-start; }
  .site-nav ul { gap: 0; }
  .site-nav a { padding: 0 6px; font-size: 13px; }
  .lede { font-size: 16px; }
  .card-summary { padding: 12px 14px; }
  .card-body { padding: 12px 14px 14px; }
  pre.golden { font-size: 12px; }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; }
}"""

    js = """<script>
(function () {
  var cards = Array.prototype.slice.call(document.querySelectorAll('.g-card'));
  var details = Array.prototype.slice.call(document.querySelectorAll('.card-details'));
  var controls = document.getElementById('js-controls');
  var status = document.getElementById('filter-status');
  var buttons = Array.prototype.slice.call(document.querySelectorAll('.filter-btn'));
  var toggleAll = document.getElementById('toggle-all');
  if (!controls || !cards.length) return;
  controls.hidden = false;

  if (window.matchMedia && window.matchMedia('(min-width: 760px)').matches) {
    details.forEach(function (d) { d.open = true; });
    if (toggleAll) toggleAll.textContent = 'Collapse all';
  }

  function applyFilter(key) {
    var shown = 0;
    cards.forEach(function (c) {
      var arm = c.getAttribute('data-arm');
      var gate = c.getAttribute('data-gate') === '1';
      var blocked = c.getAttribute('data-blocked') === '1';
      var match = key === 'all' || arm === key || (key === 'gate' && gate) || (key === 'blocked' && blocked);
      c.hidden = !match;
      if (match) shown += 1;
    });
    buttons.forEach(function (b) {
      b.classList.toggle('is-active', b.getAttribute('data-filter') === key);
    });
    if (status) {
      status.textContent = 'Showing ' + shown + ' of ' + cards.length + ' goldens.';
    }
  }

  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      applyFilter(b.getAttribute('data-filter'));
    });
  });

  if (toggleAll) {
    toggleAll.addEventListener('click', function () {
      var anyClosed = details.some(function (d) { return !d.closest('.g-card').hidden && !d.open; });
      details.forEach(function (d) {
        if (!d.closest('.g-card').hidden) d.open = anyClosed;
      });
      toggleAll.textContent = anyClosed ? 'Collapse all' : 'Expand all';
    });
  }
})();
</script>"""

    html_doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Example gallery — model-effort-router</title>
<meta name="description" content="All {total} regression goldens from evals/routing/evals.json on synthetic prompts: five-line router answers, RECOMMENDED AI badges, gates and Clarify blocks.">
<link rel="canonical" href="https://enzoo808.github.io/model-effort-router/gallery.html">
<meta name="theme-color" content="#0d1117" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230d1117'/%3E%3Crect x='7' y='8' width='18' height='3' rx='1.5' fill='%23d2a8ff'/%3E%3Crect x='7' y='14.5' width='18' height='3' rx='1.5' fill='%23e3b341'/%3E%3Crect x='7' y='21' width='18' height='3' rx='1.5' fill='%233fb950'/%3E%3C/svg%3E">
<style>
{css}
</style>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html">model<span>-</span>effort<span>-</span>router</a>
    <nav class="site-nav" aria-label="Primary">
      <ul>
        <li><a href="index.html#demo">Demo</a></li>
        <li><a href="index.html#arms">Arms</a></li>
        <li><a href="how-it-works.html">How it decides</a></li>
        <li><a href="index.html#routing-map">Map</a></li>
        <li><a href="index.html#examples">Examples</a></li>
        <li><a href="gallery.html" aria-current="page">Gallery</a></li>
        <li><a href="index.html#reliability">Reliability</a></li>
        <li><a href="index.html#evidence">Evidence</a></li>
        <li><a href="evidence.html">Evidence page</a></li>
        <li><a href="index.html#faq">FAQ</a></li>
        <li><a href="https://github.com/enzoo808/model-effort-router">GitHub</a></li>
      </ul>
    </nav>
  </div>
</header>

<main id="main" class="wrap gallery-page">
  <p class="eyebrow">Generated from evals/routing/evals.json · policy {esc(policy_version)}</p>
  <h1>Example gallery: all {total} regression goldens</h1>
  <p class="lede">Every answer prints five lines — <code>Claude:</code>, <code>Antigravity:</code>, <code>OpenCode:</code> (<code>#1</code> / <code>#2</code>), <code>OpenCode Free:</code> (Rule FR2) and <code>Evidence:</code> — with one <code>✅ RECOMMENDED AI</code> badge (or a Step-0 <code>Clarify:</code> line when ambiguous). All {total} examples below are the router's regression goldens on synthetic prompts, rendered in <code>evals.json</code> order.</p>

  <ul class="summary-strip" aria-label="Computed summary counts">
    <li><span class="k-num">{total}</span><span class="k-lbl">Total goldens</span></li>
    <li><span class="k-num">{arm_counts['fr']}</span><span class="k-lbl">OpenCode Free (FR)</span></li>
    <li><span class="k-num">{arm_counts['ag']}</span><span class="k-lbl">Antigravity (AG)</span></li>
    <li><span class="k-num">{arm_counts['oc']}</span><span class="k-lbl">OpenCode (OC)</span></li>
    <li><span class="k-num">{arm_counts['cl']}</span><span class="k-lbl">Claude (CL)</span></li>
    <li><span class="k-num">{clarify_count}</span><span class="k-lbl">Step-0 Clarify</span></li>
    <li><span class="k-num">{gate_count}</span><span class="k-lbl">Gate cases</span></li>
  </ul>

  <nav class="jump-nav" aria-label="Jump to group">
    <p class="jump-nav-title">Jump to first card in group</p>
    <ul>
      {jump_links_html}
    </ul>
  </nav>

  <div class="controls" id="js-controls" hidden>
    <div class="filter-bar" role="group" aria-label="Filter goldens by group">
      {filter_buttons_html}
    </div>
    <button type="button" class="toggle-btn" id="toggle-all">Expand all</button>
  </div>
  <p class="filter-status" id="filter-status">Showing {total} of {total} goldens.</p>

  <section class="cards" id="gallery-cards" aria-label="Regression golden cards">
    {"".join(cards_html)}
  </section>
</main>

<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <strong>model-effort-router</strong> · Routes across Claude, Antigravity, OpenCode Go and OpenCode Free by capability and protects each subscription's limits. MIT.
    </div>
    <ul class="footer-links">
      <li><a href="https://github.com/enzoo808/model-effort-router">README</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/blob/main/README.tr.md">Türkçe</a></li>
      <li><a href="index.html">Home</a></li>
      <li><a href="how-it-works.html">How it decides</a></li>
      <li><a href="evidence.html">Evidence page</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/blob/main/CHANGELOG.md">Changelog</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/blob/main/skill/opencode-benchmarks.md">Benchmarks</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/blob/main/skill/opencode-evidence.json">Evidence JSON</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/blob/main/LICENSE">License</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/discussions">Discussions</a></li>
    </ul>
  </div>
</footer>
{js}
</body>
</html>
'''
    card_count = len(re.findall(r'class="g-card"', html_doc))
    if card_count != total:
        raise AssertionError(f"card count {card_count} != eval count {total}")
    return html_doc, total


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if docs/gallery.html is stale")
    args = ap.parse_args()
    html_doc, total = build()
    content = html_doc.encode("utf-8")
    if args.check:
        if not OUT.exists():
            print("gallery page FAILED: docs/gallery.html is missing; run python scripts/build_gallery_page.py")
            return 1
        current = OUT.read_bytes()
        if current != content:
            print(f"gallery page FAILED: docs/gallery.html is stale ({len(current)} bytes, expected {len(content)}); "
                  "run python scripts/build_gallery_page.py")
            return 1
        card_count = len(re.findall(rb'class="g-card"', current))
        if card_count != total:
            print(f"gallery page FAILED: {card_count} cards != {total} evals; run python scripts/build_gallery_page.py")
            return 1
        print(f"gallery page OK: docs/gallery.html has {card_count} cards matching {total} evals ({len(content)} bytes)")
        return 0
    OUT.write_bytes(content)
    print(f"wrote {OUT.relative_to(ROOT)} ({total} cards, {len(content)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
