#!/usr/bin/env python3
"""Isolated cold run: one `claude -p` process per eval, empty cwd, SKILL.md as system prompt, prompt on stdin.

    python run_cold.py --out DIR [--ids l1,tg5] [--jobs 12]

Resumable: a case with a verified eval-<id>.txt in DIR is not run again.
Exit codes: 0 done, 2 usage limit / auth, 3 model or isolation not verified.
"""
import argparse, json, os, re, subprocess, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
MODEL = "claude-sonnet-5-6"
FLAGS = ["--model", MODEL, "--tools", "", "--setting-sources", "", "--strict-mcp-config",
         "--no-session-persistence", "--output-format", "json", "--verbose"]
stop, lock = threading.Event(), threading.Lock()
exit_code = 0


def halt(code, msg):
    global exit_code
    stop.set()
    exit_code = max(exit_code, code)
    print("STOP:", msg, flush=True)


def run(item, skill, out, meta):
    cid = item["id"]
    if stop.is_set():
        return
    # the parent session's own variables (effort, session id, host) must not reach the child
    env = {k: v for k, v in os.environ.items() if not re.match(r"(?i)(claude|anthropic|mcp_)", k)}
    with tempfile.TemporaryDirectory(prefix="cold-", ignore_cleanup_errors=True) as cwd:
        try:
            p = subprocess.run(["claude", "-p", *FLAGS, "--system-prompt-file", str(skill)], input=item["prompt"],
                               capture_output=True, encoding="utf-8", cwd=cwd, env=env, timeout=900)
        except subprocess.TimeoutExpired:
            print(cid, "TIMEOUT", flush=True)
            return
    try:
        ev = json.loads(p.stdout)
    except ValueError:
        return halt(2, f"{cid}: rc={p.returncode} {(p.stdout + p.stderr)[:300]}")
    init = next((e for e in ev if e.get("subtype") == "init"), {})
    res = next((e for e in ev if e.get("type") == "result"), {})
    models = {m: u.get("outputTokens") for m, u in (res.get("modelUsage") or {}).items()}
    text = res.get("result") or ""
    stops = [e["message"].get("stop_reason") for e in ev if e.get("type") == "assistant"]
    m = {"models": models, "verified": list(models) == [MODEL],
         "isolation": {k: init.get(k) for k in ("tools", "mcp_servers", "skills", "plugins", "slash_commands")},
         "is_error": res.get("is_error"), "stop_reason": res.get("stop_reason") or stops[-1:],
         "cost_usd": res.get("total_cost_usd")}
    # the safety classifier stopped Sonnet and the CLI moved to another model: "could not run", answer discarded
    if any(e.get("subtype") == "model_refusal_fallback" for e in ev):
        m["not_run"] = "classifier"
    if res.get("is_error") or "refusal" in json.dumps([m["stop_reason"], stops]):
        m["error"] = text[:400]
    with lock:
        meta[cid] = m
        (out / "models.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    if "not_run" in m:
        print(cid, "NOT RUN: classifier", flush=True)
        return
    if "error" in m:
        print(cid, "ERROR", m["stop_reason"], text[:200], flush=True)
        if re.search(r"(?i)limit|log ?in|authenticat|401|429", text):
            halt(2, cid)
        return
    if not m["verified"]:
        return halt(3, f"{cid}: models={models}")
    if m["isolation"]["tools"] or m["isolation"]["mcp_servers"]:
        return halt(3, f"{cid}: not isolated {m['isolation']}")
    (out / f"eval-{cid}.txt").write_text(text.strip() + "\n", encoding="utf-8", newline="\n")
    print(cid, "ok", flush=True)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--out", required=True)
    a.add_argument("--ids")
    a.add_argument("--jobs", type=int, default=12)
    a = a.parse_args()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    evals = json.loads((REPO / "evals/routing/evals.json").read_text(encoding="utf-8"))["evals"]
    want = a.ids.split(",") if a.ids else [e["id"] for e in evals]
    mf = out / "models.json"
    meta = json.loads(mf.read_text(encoding="utf-8")) if mf.exists() else {}
    skill = REPO / "skill/SKILL.md"
    with tempfile.TemporaryDirectory(prefix="skill-") as d:
        alt = Path(d) / "SKILL.md"
        src = skill.read_text(encoding="utf-8")
        assert src.count("\nAG-OPT: confirmed\n") == 1
        alt.write_text(src.replace("\nAG-OPT: confirmed\n", "\nAG-OPT: unconfirmed\n"), encoding="utf-8", newline="\n")
        todo = [e for e in evals if e["id"] in want and "not_run" not in meta.get(e["id"], {}) and not (out / f"eval-{e['id']}.txt").exists()]
        with ThreadPoolExecutor(min(a.jobs, 12)) as ex:
            for f in [ex.submit(run, e, alt if e.get("install_variant") else skill, out, meta) for e in todo]:
                f.result()
    left = [i for i in want if not (out / f"eval-{i}.txt").exists()]
    print(f"done {len(want) - len(left)}/{len(want)}; missing: {left}")
    raise SystemExit(exit_code)


main()
