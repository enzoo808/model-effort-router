#!/usr/bin/env python3
"""Build docs/evidence.html from skill/opencode-evidence.json and the derive scripts.

    python scripts/build_evidence_page.py          # write docs/evidence.html
    python scripts/build_evidence_page.py --check  # fail if docs/evidence.html is stale

Everything numeric is read or derived from the repository: the evidence JSON, the
policy mirror, and the VR1 / CF1 logic imported from derive_opencode_rows.py and
derive_badges.py (no rule is copied here). Output is deterministic (sorted rows,
no timestamps, UTF-8, LF). Stdlib only.
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import derive_badges as db  # noqa: E402
import derive_opencode_rows as doc  # noqa: E402

EVIDENCE = ROOT / "skill" / "opencode-evidence.json"
POLICY = ROOT / "evals" / "policy" / "routing_policy.json"
OUT = ROOT / "docs" / "evidence.html"
DS = "DeepSeek V4.1 Flash"

ROW_LABEL = {"other": "anything else"}
CELL_LABEL = {"le2": "≤ 2", "3": "= 3"}


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def fmt_num(value) -> str:
    if value is None:
        return "n/p"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    if isinstance(value, float):
        return f"{value:.6g}"
    return str(value)


def row_name(row: str) -> str:
    return ROW_LABEL.get(row, row)


def anchor_key(anchor: str) -> str:
    return db.OC_ALIAS.get(anchor, anchor)


def rev_tag(revision: str | None) -> str:
    if not revision:
        return '<span class="rev rev-none">—</span>'
    if revision.startswith("1214"):
        return '<span class="rev rev-1214">1214</span>'
    if revision.startswith("1017"):
        return '<span class="rev rev-1017">1017 fallback</span>'
    return f'<span class="rev rev-none">{esc(revision.split()[0])}</span>'


def bar_svg(value: float, maximum: float) -> str:
    width = 100.0 * value / maximum if maximum else 0.0
    width = max(2.0, min(100.0, round(width, 1)))
    return f'<svg class="ebar" viewBox="0 0 100 8" aria-hidden="true"><rect width="{width:.1f}" height="8" rx="3"/></svg>'


def wrap_table(caption: str, head: list[str], rows: list[str], kind: str) -> str:
    ths = "".join(f'<th scope="col">{h}</th>' for h in head)
    return (f'<div class="table-wrap t-{kind}"><table><caption>{esc(caption)}</caption>'
            f'<thead><tr>{ths}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


def pool_outcome(name: str, info: dict, share: float | None, ev: dict) -> str:
    status = info.get("status", "")
    if name == "Gemini 4 Argon":
        return "GM1-only overlay; never a VR1 pair slot (above the 2% ceiling)"
    if info.get("trains_on_prompts"):
        return "excluded in the confidential default (trains on prompts)"
    if name not in doc.CANDIDATES:
        return f"not a VR1 candidate ({status})"
    if share is None:
        return "no tasks/month (n/p)"
    if share > doc.CEILING + 1e-9:
        return f"above the {doc.CEILING:g}% share ceiling"
    return "compared in VR1 (confidential default)"


def build() -> str:
    ev = json.loads(EVIDENCE.read_text(encoding="utf-8"))
    policy = json.loads(POLICY.read_text(encoding="utf-8"))
    policy_version = policy["policy_version"]
    pool = policy["pool"]["models"]
    badges, _ag, _ev, _pol = db.derive(ev, policy)
    ds_revisions = (ev.get("pool_revisions", {}).get(DS, {}).get("anchor_revisions") or {})

    # Pool table: shared Go allowance weight for every pool model.
    pool_rows = []
    for name in sorted(pool):
        info = pool[name]
        tpm = info.get("tasks_per_month")
        share = doc.share_of(policy, name)
        share_eff = max(share, doc.S0) if share is not None else None
        outcome = pool_outcome(name, info, share, ev)
        tier = info.get("tier", "—")
        tier_label = {"B": "B · Routable", "N": "N · Non-confidential only", "P": "P · Premium",
                      "G": "G · Gemini (GM1)", "D": "D · Dominated", "—": "— · Unrated"}.get(tier, tier)
        pool_rows.append(
            f'<tr><th scope="row">{esc(name)}</th><td>{esc(tier_label)}</td>'
            f'<td>{esc("n/p" if tpm is None else tpm)}</td>'
            f'<td>{esc("n/p" if share is None else f"{share:.2f}%")}</td>'
            f'<td>{esc("n/p" if share_eff is None else f"{share_eff:.2f}%")}</td>'
            f'<td>{esc(outcome)}</td></tr>')
    pool_table = wrap_table(
        f"OpenCode Go pool at {policy_version}: tasks per month, share of the one shared allowance (100 ÷ tasks/mo), "
        f"share_eff = max(share, {doc.S0:g}), and whether the model enters VR1 in the confidential default.",
        ["Model", "Tier / status", "Tasks/mo", "Share", "share_eff", "In VR1 (confidential default)"],
        pool_rows, "pool")

    # Global set of candidates removed by the ceiling / status (not by gates).
    global_ceiling_excluded = {m for m in doc.CANDIDATES
                               if doc.share_of(policy, m) is None
                               or doc.share_of(policy, m) > doc.CEILING + 1e-9}

    toc = []
    sections = []
    for row in db.ROW_ORDER:
        slug = row.replace("_", "-")
        label = row_name(row)
        toc.append(f'<li><a href="#row-{slug}">{esc(label)}</a></li>')
        cands = doc.candidates_for("confidential", row, policy, ev)
        perf, sh, _rated, _n_row, _used = doc.compute(ev, policy, "confidential", row)
        e_vals = {m: perf[m] / sh[m] for m in perf}
        left_pair, left_why = doc.vr1_pair(ev, policy, row, "left", "confidential")
        right_pair, right_why = doc.vr1_pair(ev, policy, row, "right", "confidential")
        left_free, _ = doc.fr2_pick(ev, policy, row, "left", "confidential")
        right_free, _ = doc.fr2_pick(ev, policy, row, "right", "confidential")
        fr_label = doc.FREE_DISPLAY.get(left_free, "none usable") if left_free == right_free else (
            f"{doc.FREE_DISPLAY.get(left_free, 'none')} / {doc.FREE_DISPLAY.get(right_free, 'none')}")

        parts = [f'<section class="ev-row" id="row-{slug}" aria-labelledby="row-{slug}-title">',
                 f'<h2 id="row-{slug}-title">{esc(label)}</h2>']
        parts.append(
            f'<p class="ev-pair"><strong>VR1 left</strong> (D ≤ 2, R ≤ 2): '
            f'<span class="pick">#1</span> {esc(left_pair[0])} · <span class="pick alt">#2</span> {esc(left_pair[1])} '
            f'&nbsp;|&nbsp; <strong>VR1 right</strong> (D = 3 or R = 3): '
            f'<span class="pick">#1</span> {esc(right_pair[0])} · <span class="pick alt">#2</span> {esc(right_pair[1])} '
            f'&nbsp;|&nbsp; <strong>FR2 free</strong>: {esc(fr_label)}</p>')

        # Gate / exclusion notes
        not_compared = [m for m in doc.CANDIDATES if m not in cands]
        conf_removed = [m for m in doc.CONF_REMOVE if m in not_compared]
        row_gated = [m for m in not_compared if m not in global_ceiling_excluded and m not in doc.CONF_REMOVE]
        notes = []
        if conf_removed:
            notes.append("Excluded by the confidential default: " + ", ".join(sorted(conf_removed))
                         + " (trains on prompts).")
        if row_gated:
            notes.append("Excluded by a row gate: " + ", ".join(sorted(row_gated)) + ".")
        if row in db.GM1_ROWS:
            notes.append("Gemini 4 Argon is GM1-only: it is OpenCode #1 in the right-hand column (D = 3 or R = 3) "
                         "of this row and is never a VR1 pair slot or a left-column pick.")
        if notes:
            parts.append('<p class="note ev-note">' + " ".join(esc(n) for n in notes) + "</p>")

        # Anchors table
        tags_keys = {}
        for a in doc.TAGS[row]:
            tags_keys[anchor_key(a)] = a
        cf1_keys = {anchor_key(a) for a in db.anchors_of(row)}
        anchor_rows = []
        for key in sorted(tags_keys, key=lambda s: s.lower()):
            anc = ev["anchors"].get(key, {})
            ds_val = anc.get("values", {}).get(DS)
            feeds = "CF1, VR1" if key in cf1_keys else "VR1 only"
            rev = ds_revisions.get(key) if ds_val is not None else None
            tag = rev_tag(rev) if ds_val is not None else '<span class="rev rev-none">n/p</span>'
            anchor_rows.append(
                f'<tr><th scope="row">{esc(tags_keys[key])}</th>'
                f'<td>{esc(fmt_num(ds_val))}</td><td>{tag}</td><td>{esc(feeds)}</td></tr>')
        parts.append("<h3>Anchors and per-anchor revision tags</h3>")
        parts.append(wrap_table(
            f"Anchors feeding {label}: DeepSeek V4.1 Flash value and revision tag (1214 or 1017 fallback).",
            ["Anchor", "DeepSeek V4.1 Flash", "Revision tag", "Feeds"],
            anchor_rows, "anchors"))

        # Candidate table
        ordered = sorted([m for m in cands if m in perf], key=lambda m: (-e_vals[m], m.lower()))
        ordered += sorted([m for m in cands if m not in perf], key=lambda m: m.lower())
        max_e = max(e_vals.values()) if e_vals else 0.0
        cand_rows = []
        for name in ordered:
            tpm = doc.tasks_per_month(policy, name)
            share = doc.share_of(policy, name)
            if name in perf:
                p = perf[name]
                e = e_vals[name]
                perf_cell = f'{p * 100:.1f}%'
                e_cell = f'{e:.2f}{bar_svg(e, max_e)}'
            else:
                perf_cell = e_cell = "n/p"
            cand_rows.append(
                f'<tr><th scope="row">{esc(name)}</th>'
                f'<td>{esc("n/p" if tpm is None else tpm)}</td>'
                f'<td>{esc("n/p" if share is None else f"{share:.2f}%")}</td>'
                f'<td>{esc("n/p" if tpm is None else f"{sh[name]:.2f}%")}</td>'
                f'<td>{perf_cell}</td><td class="num">{e_cell}</td></tr>')
        parts.append("<h3>Compared OpenCode models — VR1</h3>")
        parts.append(wrap_table(
            f"OpenCode models compared for {label} in the confidential default: tasks/month, share, share_eff, "
            f"perf, E = perf ÷ share_eff.",
            ["Model", "Tasks/mo", "Share", "share_eff", "perf", "E"],
            cand_rows, "cand"))

        # Badge cells table
        badge_rows = []
        for d, r, _cell_txt in db.TABLE_COLS:
            cell = badges[(row, d, r)]
            labels = cell["labels"]
            pf = " / ".join(str(cell["perf"].get(arm, "n/p")) for arm in ("Claude", "Antigravity", "OpenCode", "OpenCode Free"))
            badge_rows.append(
                f'<tr><th scope="row">D = {esc(d)}, R {esc(CELL_LABEL[r])}</th>'
                f'<td>{esc(labels["Claude"])}</td><td>{esc(labels["Antigravity"])}</td>'
                f'<td>{esc(labels["OpenCode"])}</td><td>{esc(labels.get("OpenCode Free", "none"))}</td>'
                f'<td>{esc(pf)}</td><td><code>{esc(db.rk(cell))}</code></td></tr>')
        parts.append("<h3>Badge cells — CF1 + FR2, derived</h3>")
        parts.append(wrap_table(
            f"CF1 badge cells for {label}: four arm lines, perf C / A / O / F and derived order.",
            ["Cell", "Claude line", "Antigravity line", "OpenCode #1", "OpenCode Free", "perf C / A / O / F", "Badge cell"],
            badge_rows, "badge"))
        parts.append("</section>")
        sections.append("\n".join(parts))

    body = "\n".join(sections)
    html_doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Evidence page — model-effort-router</title>
<meta name="description" content="Per capability row: compared OpenCode models, VR1 perf/E and pairs, CF1 badge cells, and per-anchor DeepSeek V4.1 Flash revision tags (1214 or 1017 fallback).">
<link rel="canonical" href="https://enzoo808.github.io/model-effort-router/evidence.html">
<meta name="theme-color" content="#0d1117" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230d1117'/%3E%3Crect x='7' y='8' width='18' height='3' rx='1.5' fill='%23d2a8ff'/%3E%3Crect x='7' y='14.5' width='18' height='3' rx='1.5' fill='%23e3b341'/%3E%3Crect x='7' y='21' width='18' height='3' rx='1.5' fill='%233fb950'/%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/site.css">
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
        <li><a href="gallery.html">Gallery</a></li>
        <li><a href="index.html#reliability">Reliability</a></li>
        <li><a href="index.html#evidence">Evidence</a></li>
        <li><a href="evidence.html" aria-current="page">Evidence page</a></li>
        <li><a href="index.html#faq">FAQ</a></li>
        <li><a href="https://github.com/enzoo808/model-effort-router">GitHub</a></li>
      </ul>
    </nav>
  </div>
</header>

<main id="main" class="wrap evidence-page">
  <p class="eyebrow">Generated from skill/opencode-evidence.json · policy {esc(policy_version)}</p>
  <h1>Evidence page: how each capability row was compared</h1>
  <p class="lede">Every capability row's OpenCode VR1 comparison, the anchors behind it with DeepSeek V4.1 Flash revision tags, and the derived CF1 badge cells. The page is built by <code>scripts/build_evidence_page.py</code> from the evidence JSON and the derive scripts; nothing here is typed by hand.</p>

  <ul class="ev-kpis">
    <li><strong>Confidential default:</strong> models that train on prompts (Muse Spark 1.3 Contributor) are excluded from every comparison.</li>
    <li><strong>Shared Go allowance:</strong> paid Go models share one monthly allowance; each model's limit is its weight — shown as tasks/mo and share = 100 ÷ tasks/mo (ceiling {doc.CEILING:g}%).</li>
    <li><strong>Gemini 4 Argon is GM1-only:</strong> an overlay for the six GM1 rows' right-hand column (and A1-OC #2 after a shortfall), never a VR1 pair slot.</li>
  </ul>

  <section aria-labelledby="reading-title">
    <h2 id="reading-title">How to read this page</h2>
    <div class="note">
      <p><strong>VR1</strong> picks each row's OpenCode pair in the confidential default: <code>share = 100 ÷ tasks/mo</code>,
      <code>share_eff = max(share, {doc.S0:g})</code>, <code>perf</code> is the mean ratio to the best candidate on the row's
      ratio anchors, <code>E = perf ÷ share_eff</code>. Eligibility floor F = {doc.FLOOR["left"]:g}% left / {doc.FLOOR["right"]:g}% right;
      tie band k = {doc.K:g}. <strong>FR2</strong> picks the free Zen twin (DeepSeek V4.1 Flash 1214 Free or Muse Ember 1.1 Free)
      on the same anchors with share ignored (ties under k = {doc.K:g} break to wider limits, Muse Ember 1.1).
      <strong>CF1</strong> compares the Claude line, Antigravity line, OpenCode <code>#1</code> and OpenCode Free
      on the row's own anchors for the badge cell (tie order FR, OC, AG, CL). The derivation scripts remain the source of truth —
      <code>scripts/derive_opencode_rows.py</code> and <code>scripts/derive_badges.py</code>.</p>
      <p><strong>Revision tags:</strong> DeepSeek V4.1 Flash is served as build 1214; each anchor below is tagged
      <span class="rev rev-1214">1214</span> when its value measures that build, or
      <span class="rev rev-1017">1017 fallback</span> when no 1214 row is published (nearest same-family measurement).
      Anchors where DeepSeek is not published show <span class="rev rev-none">— (n/p)</span>.</p>
    </div>
  </section>

  <section aria-labelledby="pool-title">
    <h2 id="pool-title">Pool weights and gates</h2>
    <p class="section-intro">All paid OpenCode Go models share <strong>one</strong> allowance. The informational tasks/month
    column (one Arena snapshot) sets each model's share of that allowance, and the share ceiling decides who can enter VR1.</p>
    {pool_table}
  </section>

  <nav class="ev-toc" aria-labelledby="toc-title">
    <h2 id="toc-title">Capability rows</h2>
    <ol>{"".join(toc)}</ol>
  </nav>

  {body}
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
      <li><a href="gallery.html">Gallery</a></li>
      <li><a href="how-it-works.html">How it works</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/blob/main/CHANGELOG.md">Changelog</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/blob/main/skill/opencode-benchmarks.md">Benchmarks</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/blob/main/skill/opencode-evidence.json">Evidence JSON</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/blob/main/LICENSE">License</a></li>
      <li><a href="https://github.com/enzoo808/model-effort-router/discussions">Discussions</a></li>
    </ul>
  </div>
</footer>
</body>
</html>
'''
    return html_doc


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if docs/evidence.html is stale")
    args = ap.parse_args()
    content = build().encode("utf-8")
    if args.check:
        if not OUT.exists():
            print("evidence page FAILED: docs/evidence.html is missing; run python scripts/build_evidence_page.py")
            return 1
        current = OUT.read_bytes()
        if current != content:
            print(f"evidence page FAILED: docs/evidence.html is stale ({len(current)} bytes, expected {len(content)}); "
                  "run python scripts/build_evidence_page.py")
            return 1
        print(f"evidence page OK: docs/evidence.html matches the evidence and derive scripts ({len(content)} bytes)")
        return 0
    OUT.write_bytes(content)
    print(f"wrote {OUT.relative_to(ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
