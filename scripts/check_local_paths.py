#!/usr/bin/env python3
"""Fail when a file carries a local home-directory path (and with it a real account name).

Run logs and grader output copy absolute paths into evals/. This check rejects any
home path whose account part is not a placeholder, in every form seen so far:

    <drive>:\\Users\\<name>   <drive>:/Users/<name>   JSON-escaped \\\\Users\\\\<name>   /Users/<name>
    /c/Users/<name>   /home/<name>   <drive>--Users-<name> (Claude Code project folders)
    percent-encoded separators

Allowed account parts: <user>, %USERNAME%, $USER, ${...}, {name}, *, ... and the CI
account `runner`. The pattern is generic: no real name is written here. When the local
account name contains a digit, its bare form is searched for as well (this cannot
false-positive on a plain word, and it is a no-op on CI).

Files: everything git tracks plus untracked files that are not ignored. Reports print the
file and line only, never the matched name, because CI logs are public.

    python scripts/check_local_paths.py
    python scripts/check_local_paths.py --selftest
"""
from __future__ import annotations

import argparse
import getpass
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEP = r"(?:[\\/]+|%5c|%2f)"
NAME = r"(?!<|%[a-z_]+%|\$|\{|\*|\.\.\.|runner\b)[^\s\\/\"'`<>|:*?]"
LEAK = re.compile(
    rf"[a-z](?::|%3a){SEP}users{SEP}{NAME}"             # C:\Users\<name>, D:/Users/<name>
    rf"|\\+users\\+{NAME}"                              # \Users\<name> without a drive
    rf"|(?<![\w.:/-])(?:/mnt)?(?:/[a-z])?/users{SEP}{NAME}"  # /Users/<name>, /c/Users/<name>
    rf"|(?<![\w.:/-])/home{SEP}{NAME}"                     # /home/<name>
    rf"|(?<![a-z0-9])[a-z]--users-{NAME}",              # D--Users-<name>-...
    re.I,
)


def account() -> str | None:
    try:
        name = getpass.getuser()
    except Exception:  # no account information in this environment
        return None
    return name if len(name) >= 6 and re.search(r"\d", name) else None


def leaks(text: str, name: str | None = None) -> list[int]:
    """Line numbers that carry a local path (or the bare account name)."""
    return [n for n, line in enumerate(text.split("\n"), 1)
            if LEAK.search(line) or (name and name.lower() in line.lower())]


def selftest() -> int:
    u, h, who = "Users", "home", "jdoe42"                 # joined below so this file stays clean
    bad = [f"C:\\{u}\\{who}\\x", f"C:\\\\{u}\\\\{who}\\\\x", f"D:/{u}/{who}/x", f"see /{u}/{who}/x",
           f"/c/{u}/{who}/x", f"/mnt/c/{u}/{who}", f"(/{h}/{who}/x)", f"D--{u}-{who}-Desktop",
           f"c:\\{u.lower()}\\12345678", f"C%3A%5C{u}%5C{who}", f"\\{u}\\{who}"]
    good = [f"C:\\{u}\\<user>\\x", f"C:\\\\{u}\\\\<user>\\\\x", f"/{u}/<name>/x", f"D:/{u}/%USERNAME%/x",
            f"/{u}/$USER/x", f"/{h}/runner/work", f"/{h}/<user>", f"D--{u}-<user>-x", "<local path>",
            "customers/users/systems?", "https://api.github.com/users/octocat", "~/.claude/skills",
            "%USERPROFILE%\\.claude", f"https://example.com/{h}/page"]
    errors = [f"missed: case {i}" for i, s in enumerate(bad) if leaks("ok\n" + s) != [2]]
    errors += [f"false alarm: {s}" for s in good if leaks(s)]
    if leaks("owner 12ab34cd", "12ab34cd") != [1]:
        errors.append("missed: bare account name")
    if errors:
        print("local path self-test FAILED:")
        print("\n".join(f"  - {e}" for e in errors))
        return 1
    print(f"local path self-test OK: {len(bad) + 1} leaks rejected, {len(good)} placeholders and look-alikes accepted")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    if ap.parse_args().selftest:
        return selftest()
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=ROOT, capture_output=True, check=True)
    names = [n for n in out.stdout.decode("utf-8").split("\0") if n and (ROOT / n).is_file()]
    name, bad = account(), []
    for rel in names:
        if leaks(rel, name):
            bad.append("a file name")
        hits = leaks((ROOT / rel).read_bytes().decode("utf-8", "replace"), name)
        bad += [f"{rel}:{n}" for n in hits[:5]] + ([f"{rel}: {len(hits) - 5} more lines"] if len(hits) > 5 else [])
    if bad:
        print("local paths FAILED: replace the path with <local path>, or the account name with <user>:")
        print("\n".join(f"  - {b}" for b in bad))
        return 1
    print(f"local paths OK: {len(names)} files carry no home-directory path")
    return 0


if __name__ == "__main__":
    sys.exit(main())
