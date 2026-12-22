#!/usr/bin/env python3
"""../full/run_cold.py for any model: same code, flags and isolation; only the model id changes.

    python run_matrix.py --model claude-opus-5-6 --out DIR [--ids a,b] [--jobs 12]

No --effort is passed: the CLI default applies, as in ../full/.
"""
import sys
from pathlib import Path

src = Path(__file__).resolve().parent.parent / "full" / "run_cold.py"
i = sys.argv.index("--model")
model = sys.argv[i + 1]
del sys.argv[i:i + 2]
body, tail = src.read_text(encoding="utf-8").rsplit("\nmain()", 1)
assert not tail.strip()
ns = {"__name__": "run_cold", "__file__": str(src)}
exec(compile(body, str(src), "exec"), ns)
ns["MODEL"] = model
ns["FLAGS"][ns["FLAGS"].index("--model") + 1] = model
ns["main"]()
