#!/usr/bin/env python3
"""Isolated cold run (iteration-73): iteration-72's full/run_cold.py with the model as an argument and two input forms.

    python run_cold.py --model claude-opus-5-6 --out DIR [--form system|args] [--no-guard] [--ids a,b] [--jobs 12]

--form system  SKILL.md is the system prompt, the case prompt is the user message (the matrix method).
--form args    how /model-secici arrives in Claude Code: default system prompt, the user message is the skill
               body (no frontmatter) followed by "ARGUMENTS: <prompt>".
--no-guard     SKILL.md without its IN1 block (the "before" run).
"""
import re
import sys
from pathlib import Path


def take(flag, default=None, value=True):
    if flag not in sys.argv:
        return default
    i = sys.argv.index(flag)
    v = sys.argv[i + 1] if value else True
    del sys.argv[i:i + (2 if value else 1)]
    return v


model, form = take("--model"), take("--form", "system")
no_guard = take("--no-guard", False, value=False)
assert model and form in ("system", "args")
src = Path(__file__).resolve().parent.parent / "iteration-72" / "full" / "run_cold.py"
body, tail = src.read_text(encoding="utf-8").rsplit("\nmain()", 1)
assert not tail.strip()


def swap(old, new):
    global body
    assert body.count(old) == 1, old
    body = body.replace(old, new)


swap('["claude", "-p", *FLAGS, "--system-prompt-file", str(skill)], input=item["prompt"]',
     '["claude", "-p", *FLAGS, *EXTRA(skill)], input=INPUT(skill, item["prompt"])')
swap('src = skill.read_text(encoding="utf-8")',
     'src = GUARD(skill.read_text(encoding="utf-8")); skill = Path(d) / "main.md"; '
     'skill.write_text(src, encoding="utf-8", newline="\\n")')


def guard(text):
    if not no_guard:
        return text
    out = re.sub(r"<!-- rule:IN1 -->\n.*?\n<!-- /rule:IN1 -->\n\n", "", text, flags=re.S)
    assert out != text
    return out


def as_input(skill, prompt):
    if form == "system":
        return prompt
    text = Path(skill).read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()
    return "Base directory for this skill: ~/.claude/skills/model-secici\n\n" + text + "\n\nARGUMENTS: " + prompt


ns = {"__name__": "run_cold", "__file__": str(src), "GUARD": guard, "INPUT": as_input,
      "EXTRA": lambda skill: ["--system-prompt-file", str(skill)] if form == "system" else []}
exec(compile(body, str(src), "exec"), ns)
ns["MODEL"] = model
ns["FLAGS"][ns["FLAGS"].index("--model") + 1] = model
ns["main"]()
