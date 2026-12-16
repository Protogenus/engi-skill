#!/usr/bin/env python3
"""Read-only preflight before editing a repo. Stdlib only.

Reports: instruction files present, git branch + dirty state (via
`git status --porcelain`, read-only), test/build entry points detected.
Exit 2 if uncommitted changes exist; 0 if verified clean; 3 if it could
not check (not a repo / git unavailable) — never conflate 3 with clean.
Note: git status may refresh .git/index; fsmonitor/hooks are disabled.
"""
import pathlib, subprocess, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
print(f"repo: {root}")
for name in ("AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "README.md",
             ".cursorrules", "GEMINI.md"):
    if (root / name).exists():
        print(f"instructions: {name}")
for name in ("package.json", "pyproject.toml", "Cargo.toml", "go.mod",
             "Makefile", "pom.xml", "build.gradle"):
    if (root / name).exists():
        print(f"build file: {name}")

dirty = 0
checked = False
try:
    out = subprocess.run(["git", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null", "-C", str(root), "status", "--porcelain"],
                         capture_output=True, text=True, timeout=15)
    branch = subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", str(root), "branch", "--show-current"],
                            capture_output=True, text=True, timeout=15)
    if out.returncode == 0:
        checked = True
        lines = [l for l in out.stdout.splitlines() if l.strip()]
        dirty = len(lines)
        print(f"branch: {branch.stdout.strip() or '(detached)'}")
        print(f"uncommitted entries: {dirty}")
        for l in lines[:20]:
            print(f"  {l}")
        if dirty:
            print("WARNING: preserve uncommitted work; do not reset/clean/stash")
    else:
        print("git: not a repository (or git unavailable)")
except Exception as e:  # git missing etc. — report, don't crash
    print(f"git: unavailable ({e})")
sys.exit(2 if dirty else (0 if checked else 3))  # 3 = could not check (not clean)
