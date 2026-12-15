#!/usr/bin/env python3
# prevents: a public-surface check whose selftest still passes after one of its rules is broken
"""Plant one single-line bug at a time in a copy of .github/public-surface.py; the repo test must go red each time.
The live tree is never written. Exit 0 only if the unmodified copy passes and every mutant is caught."""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET = ".github/public-surface.py"
# (label, text that must occur exactly once, replacement)
MUTANTS = [
    ("ARCHIVE row accepted when the repo is live", 'elif want == "ARCHIVE" and not r["archived"]:', 'elif want == "ARCHIVE" and r["archived"]:'),
    ("listed repo that is not public is ignored", "if name not in public:", "if name in public:"),
    ("commit identity is never checked", "if not OK_EMAIL.match(e):", "if OK_EMAIL.match(e):"),
    ("a failing latest CI run is accepted", 'elif runs[0]["conclusion"] != "success":', "elif False:"),
    ("the check's own run counts as CI", 'x["name"] != SELF_WORKFLOW and ', ""),
    ("a public repo off the table is accepted", "if want is None:", "if False:"),
]


def tests_pass(tree):
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"],
                       cwd=tree, capture_output=True, text=True, timeout=120)
    return r.returncode == 0


def main():
    skip = shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache")
    with tempfile.TemporaryDirectory(dir=None) as tmp:
        control = pathlib.Path(tmp) / "control"
        shutil.copytree(ROOT, control, ignore=skip)
        if not tests_pass(control):
            print("control FAIL: unmodified copy does not pass")
            return 1
        killed = 0
        for i, (label, old, new) in enumerate(MUTANTS):
            tree = pathlib.Path(tmp) / f"m{i}"
            shutil.copytree(ROOT, tree, ignore=skip)
            src = (tree / TARGET).read_text()
            if src.count(old) != 1:
                print(f"mutant {label}: pattern found {src.count(old)} times, want 1")
                return 1
            (tree / TARGET).write_text(src.replace(old, new))
            caught = not tests_pass(tree)
            killed += caught
            print(("killed " if caught else "LIVE   ") + label)
    print(f"mutants {killed}/{len(MUTANTS)} caught")
    return 0 if killed == len(MUTANTS) else 1


if __name__ == "__main__":
    sys.exit(main())
