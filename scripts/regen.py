#!/usr/bin/env python3
# prevents: the README Selected work table drifting from its committed source, .github/selected-work.tsv
"""Rebuild the README Selected work table from .github/selected-work.tsv (repo, what, run; tab separated)."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- selected-work:start -->", "<!-- selected-work:end -->"
ORG = "https://github.com/mpuodziukas-labs/"


def block(rows):
    out = [START, "| Repo | What | Run |", "|------|------|-----|"]
    out += [f"| [{r}]({ORG}{r}) | {w} | `{c}` |" for r, w, c in rows]
    return "\n".join(out + [END])


def main():
    rows = [ln.split("\t") for ln in (ROOT / ".github/selected-work.tsv").read_text().splitlines() if ln.strip()]
    if not rows or any(len(r) != 3 for r in rows):
        print("selected-work.tsv needs at least one row of three tab separated fields", file=sys.stderr)
        return 1
    readme = ROOT / "README.md"
    text = readme.read_text()
    if text.count(START) != 1 or text.count(END) != 1:
        print("README.md needs exactly one start and one end marker", file=sys.stderr)
        return 1
    head, rest = text.split(START)
    readme.write_text(head + block(rows) + rest.split(END)[1])
    return 0


if __name__ == "__main__":
    sys.exit(main())
