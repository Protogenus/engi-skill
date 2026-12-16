#!/usr/bin/env python3
"""Install this skill package into a skills directory.
Usage: install.py <target-skills-dir> [--dry-run] [--force]
Copies package (md + scripts) to <target>/unified-engineering/.
Refuses to overwrite an existing install without --force."""
import pathlib, shutil, sys
src = pathlib.Path(__file__).resolve().parent.parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
dry = "--dry-run" in sys.argv; force = "--force" in sys.argv
if not args:
    print(__doc__); sys.exit(3)
dest = pathlib.Path(args[0]).expanduser() / "unified-engineering"
files = [p for p in src.rglob("*") if p.is_file() and "__pycache__" not in p.parts]
print(f"{'DRY-RUN ' if dry else ''}install {len(files)} files -> {dest}")
if dest.exists() and not force and not dry:
    print("ERROR: destination exists; use --force to overwrite"); sys.exit(2)
if not dry:
    if dest.exists() and force: shutil.rmtree(dest)
    for p in files:
        d = dest / p.relative_to(src); d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, d)
    print("installed. Point your harness at", dest / "SKILL.md")
sys.exit(0)
