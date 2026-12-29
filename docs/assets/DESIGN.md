# Design system — model-effort-router

One restrained system shared by the README figures (`docs/assets/*.svg`), the
Pages landing page (`docs/assets/site.css`, `docs/index.html`), the generated
evidence page (`docs/evidence.html`) and the social preview (`docs/social-preview.html`).
No gradients, no external fonts, images or scripts; system UI sans for prose,
monospace only for model lines and code.

## Colour tokens

Semantic hues are kept from the existing assets; light variants use the same
hue family darkened until they pass on white. One accent system: arm colours
(Claude purple, Antigravity amber, OpenCode green) + interaction/badge blue.

| Token | Dark | Light | Used for |
|---|---|---|---|
| `bg` | `#0d1117` | `#ffffff` | page / figure background |
| `surface` | `#161b22` | `#f6f8fa` | cards, panels, table headers |
| `code` | `#010409` | `#ffffff` | code / answer blocks |
| `text` | `#e6edf3` | `#1f2328` | body text |
| `muted` | `#8b949e` | `#57606a` | secondary text, labels |
| `border` | `#6e7681` | `#6e7781` | all borders, rules and control outlines (UI part, ≥ 3:1) |
| `claude` | `#d2a8ff` | `#6e40c9` | Claude arm, Claude links/labels |
| `amber` | `#e3b341` | `#9a6700` | Antigravity arm |
| `green` | `#3fb950` | `#1a7f37` | OpenCode arm |
| `blue` (accent) | `#58a6ff` | `#0969da` | links, focus ring, badge, info markers |
| `badge_bg` | `#58a6ff` | `#0969da` | `RECOMMENDED AI` pill fill |
| `badge_text` | `#0d1117` | `#ffffff` | `RECOMMENDED AI` pill text |

Mode switch: `prefers-color-scheme` in CSS and `<picture>` sources in README.
Badge colour is accent blue, not an arm colour, so the badge never looks like
it belongs to OpenCode when it sits on Claude or Antigravity.

## Typography

- **Sans (text, headings, UI):** `-apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif`
- **Mono (model lines, code, benchmark names):** `ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace`

| Role | Size / line-height | Weight |
|---|---|---|
| Display / social claim | 40–48 px / 1.08 | 700 |
| H1 | 32 px / 1.2 | 700 |
| H2 | 24 px / 1.25 | 700 |
| H3 | 18 px / 1.35 | 600 |
| Body | 16 px / 1.6 | 400 |
| Small | 14 px / 1.5 | 400 |
| Caption / kicker | 12 px / 1.4, letter-spacing 0.08em uppercase | 600 |

SVG figure text is 12.5–24 px at native width; the social preview keeps every
line ≥ 22 px and the headline claim ≥ 40 px.

## Spacing

`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96` px. Section rhythm: 64 px desktop,
48 px mobile; card padding 24/16 px; inline gaps 8/12 px.

## Radii

`6 px` small controls/code chips · `10 px` buttons/code blocks · `16 px`
cards and figures · `999 px` pills/chips.

## Elevation

One shadow role only:
`--shadow: 0 8px 24px rgba(1, 4, 9, 0.45)` (dark) /
`0 8px 24px rgba(31, 35, 40, 0.12)` (light). Used on the hero panel and the
social card; everything else uses a 1 px border.

## Interaction and accessibility

- Skip link to `#main`, landmarks (`header`, `nav`, `main`, `footer`), one `h1`
  per page, logical heading order.
- Visible focus: `2px solid var(--accent)` with `2px` offset on every link,
  button and summary; never removed.
- Body text ≥ 4.5:1, large text and UI parts ≥ 3:1. Target 44 px touch height
  for links/buttons in navigation.
- Motion: none — pages and figures are static; the reduced-motion CSS block stays
  as a safeguard. The pages need no JS.
- Responsive down to 360 px; code blocks scroll horizontally with
  `overflow-x: auto`; figures scale with `max-width: 100%`; no fixed widths.

## WCAG 2.1 contrast verification

Run `python docs/assets/contrast.py` (stdlib only). It checks every pair used
by the CSS, SVGs and social preview and prints PASS/FAIL. Current result: **0
failures**; lowest ratio is light `amber on surface` at **4.57:1** (body text
threshold 4.5), lowest UI border is dark `border on surface` at **3.77:1**
(threshold 3.0).

| Pair | Dark | Light | Min |
|---|---:|---:|---:|
| text on bg | 16.02 | 15.80 | 4.5 |
| text on surface | 14.64 | 14.84 | 4.5 |
| text on code | 17.38 | 15.80 | 4.5 |
| muted on bg | 6.15 | 6.39 | 4.5 |
| muted on surface | 5.62 | 6.00 | 4.5 |
| muted on code | 6.68 | 6.39 | 4.5 |
| claude on bg | 9.72 | 6.48 | 4.5 |
| claude on surface | 8.88 | 6.09 | 4.5 |
| claude on code | 10.55 | 6.48 | 4.5 |
| amber on bg | 9.72 | 4.87 | 4.5 |
| amber on surface | 8.89 | 4.57 | 4.5 |
| amber on code | 10.55 | 4.87 | 4.5 |
| green on bg | 7.45 | 5.08 | 4.5 |
| green on surface | 6.81 | 4.77 | 4.5 |
| green on code | 8.08 | 5.08 | 4.5 |
| blue on bg | 7.49 | 5.19 | 4.5 |
| blue on surface | 6.85 | 4.88 | 4.5 |
| blue on code | 8.13 | 5.19 | 4.5 |
| badge_text on badge_bg | 7.49 | 5.19 | 4.5 |
| border on bg | 4.12 | 4.55 | 3.0 |
| border on surface | 3.77 | 4.27 | 3.0 |
| border on code | 4.47 | 4.55 | 3.0 |
| blue on bg (UI) | 7.49 | 5.19 | 3.0 |
| blue on surface (UI) | 6.85 | 4.88 | 3.0 |

Label colours reuse the same tokens: `routing-bug` amber, `data-correction`
claude purple, `docs` accent blue, `evidence` green, `good first issue` green,
`question` muted.

The evidence page adds no new colour pair: `1214` revision tags use green on
`bg`, `1017 fallback` tags use amber on `bg`, pick chips use green or accent on
`surface`, and the inline SVG bars use green on `surface`; all are covered by
the pairs above (green on surface 6.81 / 4.77, amber on bg 9.72 / 4.87, green on
bg 7.45 / 5.08, blue on surface 6.85 / 4.88, border on bg/surface as listed).

The routing map (`#routing-map` on the landing page) adds no new colour pair
either. The badge holder in each cell is a `badge_text` on `badge_bg` bar (7.49 /
5.19) plus a "✓", so it never depends on colour alone; arm names use the arm
colours on `bg` or `surface`, model text uses `text`, and the lead/tie label uses
`muted`. The table scrolls inside its own focusable region with a sticky first
column; the page itself never scrolls sideways.

The reliability section (`#reliability`) adds no new colour pair. Scores are `text` on
`bg`; the bar next to a score is `green` on `surface` with a `border` outline (6.81 /
4.77) and repeats the number beside it, so it never carries meaning alone. The advice
uses the `.note` panel and the stopped cases sit in a `surface` panel. The table reuses
the routing map's scroll region and sticky first column.

The routing map's share bar (`.rm-share`) also adds no new colour pair: its three
segments are the arm fills (`claude` / `amber` / `green`) on `surface` (UI fills, at
least 3:1 per the table above), outlined by `border`. OpenCode Go and OpenCode Free
share the green segment, as on the arm cards; the counts are written out in the tally
above the bar, in the bar's `aria-label` and in the caption below it, so the bar never
carries meaning alone. Built by `scripts/build_routing_map.py` from the badge cells.
