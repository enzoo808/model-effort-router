#!/usr/bin/env python3
"""Fail when a number or a model list copied into the docs no longer matches the data.

The eval count, the pool size and the policy iteration are written by hand into the
READMEs, the badges, hero.svg and the social preview. Nothing else compares them
with the files they describe, so they drift: the social preview once said "30
regression evals" while evals/routing/evals.json held 36.

What is checked (stdlib only, no network):
  * eval count         evals/routing/evals.json  vs README badges and prose, hero.svg,
                       docs/social-preview.html
  * pool size          evals/policy/routing_policy.json  vs "19 rated models" wording
  * policy iteration   routing_policy.json, skill/SKILL.md, CHANGELOG.md and both
                       README badges / status lines must name the same iteration
  * tier tables        every pool model must appear in the README row of its tier
  * DeepSeek revision  the 1214 served-build wording is present and every 1017
                       mention is labelled as a fallback (READMEs, docs, llms.txt)
  * Ember availability Ember is verified working from Türkiye, the stale
                       unverified-region phrase is absent, and its Zen free twin
                       (Rule 16) is named in the public pages
  * cold-run figures   passed/run per model, from the result files (build_reliability.py),
                       vs the READMEs, llms.txt, LAUNCH.md and the social preview
  * retention absence  provider prompt-storage / retention wording is absent from
                       the public pages (iteration-62 removed it)

Every pattern must match at least once in its file, so rewording a sentence cannot
silently switch a check off - it fails with "pattern not found" until the guard is
updated.

    python scripts/check_readme_facts.py [--root PATH]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    root = Path(ap.parse_args().root)

    def read(rel: str) -> str:
        return (root / rel).read_text(encoding="utf-8")

    evals = json.loads(read("evals/routing/evals.json"))["evals"]
    policy = json.loads(read("evals/policy/routing_policy.json"))
    models: dict = policy["pool"]["models"]
    n_evals, n_models = len(evals), len(models)
    iteration = re.fullmatch(r"iteration-(\d+)", policy["policy_version"])
    if not iteration:
        print(f"unexpected policy_version {policy['policy_version']!r}")
        return 1
    it = int(iteration.group(1))

    errors: list[str] = []
    checks = 0

    def expect(rel: str, pattern: str, want: int, what: str) -> None:
        nonlocal checks
        found = [int(m) for m in re.findall(pattern, read(rel))]
        if not found:
            errors.append(f"{rel}: pattern not found for {what}: /{pattern}/ (update this guard if the wording changed)")
            return
        for value in found:
            checks += 1
            if value != want:
                errors.append(f"{rel}: {what} says {value}, data says {want}")

    def require(rel: str, pattern: str, what: str, flags: int = 0) -> None:
        nonlocal checks
        if not re.search(pattern, read(rel), flags):
            errors.append(f"{rel}: pattern not found for {what}: /{pattern}/ (update this guard if the wording changed)")
        else:
            checks += 1

    def forbid(rel: str, pattern: str, what: str, flags: int = 0) -> None:
        nonlocal checks
        m = re.search(pattern, read(rel), flags)
        if m:
            errors.append(f"{rel}: forbidden {what}: matched {m.group(0)!r}")
        else:
            checks += 1

    def lines_with_1017_must_label(rel: str, must_exist: bool = True) -> None:
        nonlocal checks
        found = False
        for n, line in enumerate(read(rel).splitlines(), 1):
            if "1017" not in line:
                continue
            found = True
            if not re.search(r"fallback|yedek", line, re.I):
                errors.append(f"{rel}:{n}: 1017 is not labelled as a fallback: {line.strip()[:120]!r}")
            else:
                checks += 1
        if must_exist and not found:
            errors.append(f"{rel}: no 1017 fallback label found (update this guard if the wording changed)")

    # eval count
    expect("README.md", r"regression_evals-(\d+)", n_evals, "eval badge")
    expect("README.md", r"(\d+) deterministic regression prompts", n_evals, "eval count (features)")
    expect("README.md", r"\*\*(\d+) prompts\*\*", n_evals, "eval count (validation)")
    expect("README.tr.md", r"regresyon_eval-(\d+)", n_evals, "eval badge")
    expect("README.tr.md", r"(\d+) deterministik regresyon", n_evals, "eval count (features)")
    expect("README.tr.md", r"\*\*(\d+) prompt\*\*", n_evals, "eval count (validation)")
    expect("docs/assets/hero.svg", r"(\d+) regression evals", n_evals, "hero chip")
    expect("docs/assets/hero-light.svg", r"(\d+) regression evals", n_evals, "hero chip (light)")
    expect("docs/social-preview.html", r"(\d+) regression evals", n_evals, "social preview")
    gallery_cards = len(re.findall(r'class="g-card"', read("docs/gallery.html")))
    checks += 1
    if gallery_cards != n_evals:
        errors.append(f"docs/gallery.html: card count is {gallery_cards}, evals.json has {n_evals}")

    # cold-run figures: the result files are graded again by build_reliability.summary()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from build_reliability import summary
    cold = summary()
    for rel in ("README.md", "README.tr.md", "llms.txt", "docs/LAUNCH.md"):
        for model, r in cold.items():
            expect(rel, rf"{re.escape(model)} (?:passed )?\**(\d+)/\d+", len(r["passed"]), f"{model} cold-run passes")
            expect(rel, rf"{re.escape(model)} (?:passed )?\**\d+/(\d+)", r["ran"], f"{model} cold-run cases")
    expect("README.md", r"wrong line in (\d+) cases", len(cold["Haiku 5.5"]["badge"]), "Haiku 5.5 wrong badges")
    expect("README.tr.md", r"(\d+) vakada rozeti yanlış", len(cold["Haiku 5.5"]["badge"]), "Haiku 5.5 wrong badges")
    expect("README.md", r"stopped the other (\d+) cases", len(cold["Opus 5.6"]["stopped"]), "stopped cases")
    expect("README.tr.md", r"Kalan (\d+) vakayı", len(cold["Opus 5.6"]["stopped"]), "stopped cases")
    for model in ("Opus 5.6", "Sonnet 5.6"):              # the preview gives both one figure
        expect("docs/social-preview.html", r"Sonnet 5\.6 pass (\d+)/\d+", len(cold[model]["passed"]), f"{model} cold-run passes")
        expect("docs/social-preview.html", r"Sonnet 5\.6 pass \d+/(\d+)", cold[model]["ran"], f"{model} cold-run cases")
        expect("docs/social-preview.html", r"\((\d+) not graded\)", len(cold[model]["stopped"]), f"{model} stopped cases")

    # pool size
    expect("README.md", r"\*\*(\d+) rated models\*\*", n_models, "pool size")
    expect("README.md", r"(\d+) rated OpenCode Go models", n_models, "pool size (FAQ)")
    expect("README.tr.md", r"puanlanan (\d+) model", n_models, "pool size")
    expect("README.tr.md", r"(\d+) puanlanan OpenCode Go modeli", n_models, "pool size (FAQ)")
    expect("docs/index.html", r"(\d+) rated OpenCode Go models", n_models, "pool size (index FAQ)")
    expect("docs/assets/hero.svg", r"(\d+) rated models", n_models, "hero chip")
    expect("docs/assets/hero-light.svg", r"(\d+) rated models", n_models, "hero chip (light)")
    expect("docs/social-preview.html", r"(\d+) rated models", n_models, "social preview")

    # policy iteration
    for rel in ("docs/assets/hero.svg", "docs/assets/hero-light.svg", "docs/social-preview.html"):
        expect(rel, r"policy iteration-(\d+)", it, "policy chip")
    expect("README.md", r"routing policy is \*\*iteration-(\d+)", it, "FAQ policy version")
    expect("README.tr.md", r"Yönlendirme politikası \*\*iteration-(\d+)", it, "FAQ policy version")
    expect("docs/index.html", r"routing policy is <strong>iteration-(\d+)", it, "FAQ policy version")
    expect("claude-ai/instructions.tr.md", r"routing-policy-version: iteration-(\d+)", it, "fallback mirror version")
    expect("README.md", r"policy-iteration--(\d+)", it, "policy badge")
    expect("README.tr.md", r"politika-iteration--(\d+)", it, "policy badge")
    expect("README.md", r"Where it stands \([^)]*iteration-(\d+)\)", it, "status line")
    expect("README.tr.md", r"Durum \([^)]*iteration-(\d+)\)", it, "status line")
    expect("skill/SKILL.md", r"routing-policy-version: iteration-(\d+)", it, "SKILL.md version")
    first = re.search(r"^## iteration-(\d+)", read("CHANGELOG.md"), re.M)
    if not first:
        errors.append("CHANGELOG.md: no '## iteration-N' heading")
    elif int(first.group(1)) != it:
        errors.append(f"CHANGELOG.md: newest entry is iteration-{first.group(1)}, policy is iteration-{it}")
    else:
        checks += 1

    # DeepSeek V4.1 Flash served build is 1214; 1017 appears only as a labelled fallback.
    require("README.md", r"both serve the \*\*1214\*\* build", "DeepSeek 1214 served-build wording")
    require("README.tr.md", r"ikisi de \*\*1214\*\* sürümünü sunuyor", "DeepSeek 1214 served-build wording (tr)")
    require("docs/index.html", r"both serve the <strong>1214</strong> build", "DeepSeek 1214 served-build wording (index)")
    for rel in ("README.md", "README.tr.md", "docs/index.html", "docs/how-it-works.md", "llms.txt"):
        lines_with_1017_must_label(rel)
    for rel in ("README.md", "README.tr.md", "docs/index.html", "docs/how-it-works.md",
                "docs/LAUNCH.md", "llms.txt"):
        forbid(rel, r"deepseek-v4-1-flash-1214", "the 404 DeepSeek watch slug")

    # Muse Ember 1.1 region wording: verified working from Türkiye; no stale caveat.
    require("README.md", r"Muse Ember 1\.1 is verified working from Türkiye", "Ember availability wording")
    require("README.tr.md", r"Muse Ember 1\.1 Türkiye'den çalışır durumda doğrulandı", "Ember availability wording (tr)")
    require("docs/index.html", r"Muse Ember 1\.1 is verified working from Türkiye", "Ember availability wording (index)")
    require("docs/how-it-works.md", r"Muse Ember 1\.1 is verified working from Türkiye", "Ember availability wording (how-it-works)")
    for rel in ("README.md", "README.tr.md", "docs/index.html", "docs/how-it-works.md"):
        require(rel, r"opencode/muse-ember-1\.1-free", "Ember Zen free twin (FR2)")
        require(rel, r"OpenCode Free:", "fifth OpenCode Free output line (FR2)")
    for rel in ("README.md", "docs/index.html", "docs/how-it-works.md", "llms.txt"):
        require(rel, r"(?i)five lines|5 lines", "five-line output wording (FR2)")
        forbid(rel, r"(?i)\bfour lines\b|\ball four\b", "stale four-line output wording")
    require("README.tr.md", r"(?i)beş satır|5 satır", "five-line output wording (tr)")
    forbid("README.tr.md", r"(?i)\bdört satır|\bdördünü de\b", "stale four-line output wording (tr)")
    for rel in ("README.md", "README.tr.md", "docs/index.html", "docs/how-it-works.md",
                "docs/evidence.html"):
        forbid(rel, r"(?i)availability in Türkiye unverified|Türkiye availability unverified|Türkiye erişimi doğrulanmadı",
               "the stale Ember unverified-region caveat")

    # Data retention / prompt-storage gates were removed in iteration-62.
    for rel in ("README.md", "README.tr.md", "docs/index.html", "docs/how-it-works.md",
                "docs/LAUNCH.md", "llms.txt", "docs/evidence.html", "docs/social-preview.html"):
        for pattern, what in (
            (r"(?i)\bretention\b", "retention wording"),
            (r"(?i)\b30[- ]day\b|\b55[- ]day\b", "30/55-day retention wording"),
            (r"(?i)prompt[- ]storage", "prompt-storage wording"),
        ):
            forbid(rel, pattern, what)

    # tier tables: every pool model sits in the row of its tier
    rows = {
        "README.md": {
            "B": "**Routable**", "F": "**Free**", "N": "**Non-confidential only**",
            "G": "**Gemini (GM1)**", "P": "**Premium**", "D": "**Dominated**", "—": "**Unrated**",
        },
        "README.tr.md": {
            "B": "**Yol alınabilir**", "F": "**Ücretsiz**", "N": "**Yalnızca gizli olmayan iş**",
            "G": "**Gemini (GM1)**", "P": "**Premium**", "D": "**Baskın olunan**", "—": "**Puanlanmamış**",
        },
    }
    for rel, labels in rows.items():
        lines = read(rel).splitlines()
        for name, info in models.items():
            label = labels[info["tier"]]
            row = next((ln for ln in lines if ln.startswith("| ") and label in ln.split("|")[1]), None)
            short = name.removesuffix(" Contributor")
            checks += 1
            if row is None:
                errors.append(f"{rel}: no table row labelled {label} for {name}")
            elif short not in row:
                errors.append(f"{rel}: {name} (tier {info['tier']}) is missing from the {label} row")

    if errors:
        print("readme facts FAILED:")
        for e in errors:
            print("  -", e)
        return 1
    print(f"readme facts OK: {checks} figures and tier entries agree with {n_evals} evals, "
          f"{n_models} pool models, iteration-{it}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
