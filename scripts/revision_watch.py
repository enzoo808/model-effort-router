#!/usr/bin/env python3
"""Networked revision watch for OpenCode Go models (stdlib only; NOT run in CI).

Fetches:
  1. https://models.dev/api.json  (provider `opencode-go` + Zen DeepSeek builds)
  2. https://opencode.ai/console/go  (console model labels)
  3. Watch URLs from skill/opencode-evidence.json (e.g. AA 1214 page status)

Compares for every Go model the served build per models.dev vs the build named
in skill/opencode-evidence.json (`pool_revisions`) and the Go console label,
flags mismatches, and prints whether the AA 1214 URL returns 200.

    python scripts/revision_watch.py
"""
from __future__ import annotations

import http.client
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "skill" / "opencode-evidence.json"
POLICY = ROOT / "evals" / "policy" / "routing_policy.json"
MODELS_DEV_URL = "https://models.dev/api.json"
GO_CONSOLE_URL = "https://opencode.ai/console/go"
GO_MODELS_URL = "https://opencode.ai/zen/go/v1/models"
AA_1214_URL = "https://artificialanalysis.ai/models/deepseek-v4-1-flash"
UA = {"User-Agent": "Mozilla/5.0"}


def fetch(url: str, retries: int = 2) -> tuple[int, str]:
    last_err: Exception | None = None
    for _ in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=25) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            return e.code, ""
        except (http.client.IncompleteRead, urllib.error.URLError, TimeoutError) as e:
            last_err = e
    raise RuntimeError(f"failed to fetch {url}: {last_err}")


def check_status(url: str) -> int:
    req = urllib.request.Request(url, headers=UA, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status
    except urllib.error.HTTPError as e:
        return e.code


def norm_label(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def main() -> int:
    ev = json.loads(EVIDENCE.read_text(encoding="utf-8"))
    pool_rev: dict = ev.get("pool_revisions", {})

    _, md_raw = fetch(MODELS_DEV_URL)
    md = json.loads(md_raw)
    go_md: dict = md["opencode-go"]["models"]
    zen_md: dict = md["opencode"]["models"]

    _, console_html = fetch(GO_CONSOLE_URL)
    console_labels = [
        re.sub(r"\s+", " ", x).strip()
        for x in re.findall(r'data-layer="model-name">([^<]+)<', console_html)
    ]
    console_by_norm = {norm_label(lbl): lbl for lbl in console_labels}

    by_go_id = {v.get("go_id"): (name, v) for name, v in pool_rev.items() if v.get("go_id")}

    print("=== OpenCode Go models: models.dev vs opencode-evidence.json vs Go console ===")
    mismatches = 0
    for go_id, m in sorted(go_md.items()):
        if not isinstance(m, dict):
            continue
        md_name = m.get("name", "")
        md_canon = m.get("canonical_model_id", "") or "-"
        md_rel = m.get("release_date", "") or "-"

        tracked = by_go_id.get(go_id)
        if tracked:
            pool_name, rev = tracked
            ev_rev = rev.get("measured_revision") or (f"null ({rev['note']})" if rev.get("note") else "-")
            want_console = rev.get("console_label", pool_name)
            c_lbl = console_by_norm.get(norm_label(want_console)) or console_by_norm.get(norm_label(md_name)) or "(not on console)"
            flags = []
            if rev.get("served_revision") and rev.get("measured_revision") and rev["served_revision"] != rev["measured_revision"]:
                flags.append(f"served({rev['served_revision']})!=measured({rev['measured_revision']})")
            elif rev.get("measured_revision") and ev_rev not in (md_canon, md_name) and not md_canon.endswith(ev_rev):
                flags.append(f"evidence({ev_rev})!=models.dev({md_canon})")
            if c_lbl != "(not on console)" and norm_label(c_lbl) != norm_label(md_name):
                flags.append(f"console({c_lbl!r})!=models.dev({md_name!r})")
            flag_str = " [MISMATCH: " + "; ".join(flags) + "]" if flags else ""
            if flags:
                mismatches += 1
            print(f"  {go_id:30s} | md={md_name} ({md_canon}, {md_rel}) | ev={ev_rev} | console={c_lbl}{flag_str}")
        else:
            c_lbl = console_by_norm.get(norm_label(md_name), "(not on console)")
            print(f"  {go_id:30s} | md={md_name} ({md_canon}, {md_rel}) | ev=(untracked) | console={c_lbl}")

    print("\n=== Zen DeepSeek V4.1 Flash builds (provider `opencode`) ===")
    for zid in ("deepseek-v4.1-flash", "deepseek-v4.1-flash-ultra-fast", "deepseek-v4.1-flash-fast", "deepseek-v4.1-flash-free"):
        zm = zen_md.get(zid, {})
        print(f"  {zid:32s} | {zm.get('name','-')} | {zm.get('canonical_model_id','-')} | rel={zm.get('release_date','-')}")

    aa_status = check_status(AA_1214_URL)
    print(f"\n=== Watch URL ===")
    print(f"  AA 1214 ({AA_1214_URL}): HTTP {aa_status} (200 = ready to refresh: {'YES' if aa_status == 200 else 'NO'})")

    # D2: watch Step 5 Go cap (promo USD 60 -> if it drops, VR1 removes it)
    policy = json.loads(POLICY.read_text(encoding="utf-8"))
    want_step5_cap = policy.get("pool", {}).get("models", {}).get("Step 5", {}).get("cap_usd")
    _, go_raw = fetch(GO_MODELS_URL)
    go_list = json.loads(go_raw).get("data", []) if go_raw else []
    s5 = next((x for x in go_list if x.get("id") == "step-5"), None)
    s5_cap = ((s5 or {}).get("go") or {}).get("monthly_usage", {}).get("go")
    promo = "Step 5 gets higher usage limits for a limited time" in console_html
    if want_step5_cap is not None and s5_cap != want_step5_cap:
        mismatches += 1
        print(f"  [MISMATCH] Step 5 Go cap: /zen/go/v1/models says USD {s5_cap}, policy says USD {want_step5_cap}")
    else:
        print(f"  Step 5 Go cap: USD {s5_cap} (policy USD {want_step5_cap}; console promo banner={promo})")

    print(f"  Total flagged mismatches: {mismatches}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
