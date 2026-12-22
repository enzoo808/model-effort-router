#!/usr/bin/env python3
"""Every wrong field of the iteration-73 runs (iteration-72's matrix/analyze.py wrong(), same grader).

    python analyze.py [DIR ...]    # default: every folder here that holds a models.json
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = HERE.parent / "iteration-72" / "matrix" / "analyze.py"
ns = {"__name__": "analyze72", "__file__": str(src)}
exec(compile(src.read_text(encoding="utf-8").rsplit("\nmain()", 1)[0], str(src), "exec"), ns)
evals = json.loads((HERE.parents[1] / "evals.json").read_text(encoding="utf-8"))["evals"]
dirs = [Path(a).resolve() for a in sys.argv[1:]] or sorted(p.parent for p in HERE.rglob("models.json"))
for d in dirs:
    meta = json.loads((d / "models.json").read_text(encoding="utf-8"))
    ran = [(e, (d / f"eval-{e['id']}.txt").read_text(encoding="utf-8").strip()) for e in evals if (d / f"eval-{e['id']}.txt").exists()]
    bad = [(e["id"], w) for e, t in ran if (w := ns["wrong"](e, t))]
    print(f"{d.relative_to(HERE).as_posix()}: {len(ran) - len(bad)}/{len(ran)} passed; not run {[i for i, m in meta.items() if 'not_run' in m or 'error' in m]}; "
          f"models {sorted({k for i, m in meta.items() if 'not_run' not in m for k in m['models']})}")
    for i, w in bad:
        print("  ", i, "; ".join(f"{k}: {v['got']} (want {v['want']})" for k, v in w.items()))
