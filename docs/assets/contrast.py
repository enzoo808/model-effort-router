#!/usr/bin/env python3
"""WCAG contrast check for the iteration-60 design tokens (dark and light).

Every text/background and UI-border pair used by site.css, the SVG figures and
the social preview is listed here. Stdlib only; prints the table and exits 1 on
any failure (4.5:1 body text, 3:1 large text / UI parts).

    python docs/assets/contrast.py
"""


def lum(h):
    h = h.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def cr(a, b):
    l1, l2 = sorted((lum(a), lum(b)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


THEMES = {
    "dark": dict(bg="#0d1117", surface="#161b22", code="#010409", text="#e6edf3", muted="#8b949e",
                 border="#6e7681", claude="#d2a8ff", amber="#e3b341", green="#3fb950", blue="#58a6ff",
                 badge_bg="#58a6ff", badge_text="#0d1117"),
    "light": dict(bg="#ffffff", surface="#f6f8fa", code="#ffffff", text="#1f2328", muted="#57606a",
                  border="#6e7781", claude="#6e40c9", amber="#9a6700", green="#1a7f37", blue="#0969da",
                  badge_bg="#0969da", badge_text="#ffffff"),
}

PAIRS = [
    ("text", "bg", 4.5), ("text", "surface", 4.5), ("text", "code", 4.5),
    ("muted", "bg", 4.5), ("muted", "surface", 4.5), ("muted", "code", 4.5),
    ("claude", "bg", 4.5), ("claude", "surface", 4.5), ("claude", "code", 4.5),
    ("amber", "bg", 4.5), ("amber", "surface", 4.5), ("amber", "code", 4.5),
    ("green", "bg", 4.5), ("green", "surface", 4.5), ("green", "code", 4.5),
    ("blue", "bg", 4.5), ("blue", "surface", 4.5), ("blue", "code", 4.5),
    ("badge_text", "badge_bg", 4.5),
    ("border", "bg", 3.0), ("border", "surface", 3.0), ("border", "code", 3.0),
    ("blue", "bg", 3.0), ("blue", "surface", 3.0),
]


def main() -> int:
    bad = 0
    print(f"{'theme':5s} {'pair':26s} {'ratio':>6s} {'min':>4s} result")
    for name, t in THEMES.items():
        for fg, bg, need in PAIRS:
            r = cr(t[fg], t[bg])
            ok = r >= need
            bad += (not ok)
            print(f"{name:5s} {fg + ' on ' + bg:26s} {r:6.2f} {need:4.1f} {'PASS' if ok else 'FAIL'}")
    print("FAILURES:", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
