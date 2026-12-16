#!/usr/bin/env python3
"""Validate a unified-engineering skill package. Stdlib only, read-only.

Checks: SKILL.md frontmatter (name/description), referenced local files
exist, markdown links to local files resolve, module word budgets,
no placeholder markers. Exit 1 on any failure; prints evidence lines.
"""
import pathlib, re, sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
errors, warnings = [], []

skill = ROOT / "SKILL.md"
if not skill.exists():
    print(f"FAIL no SKILL.md in {ROOT}"); sys.exit(1)
text = skill.read_text(errors="ignore")
m = re.match(r"^---\n(.*?)\n---", text, re.S)
if not m:
    errors.append("SKILL.md missing YAML frontmatter")
else:
    fm = m.group(1)
    for field in ("name:", "description:"):
        if field not in fm:
            errors.append(f"SKILL.md frontmatter missing {field}")
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if desc and len(desc.group(1)) > 1024:
        warnings.append(f"description {len(desc.group(1))} chars > 1024")

md_files = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)
for p in md_files:
    raw = p.read_text(errors="ignore")
    t = re.sub(r"`[^`]*`", "", raw)  # ignore quoted examples for prose checks
    rel = p.relative_to(ROOT)
    words = len(t.split())
    if rel.parts[0] == "references" and words > 1400:
        warnings.append(f"{rel}: {words} words (budget 1400)")
    for marker in ("TODO", "FIXME", "Lorem ipsum", "<placeholder>"):
        if marker in t:
            errors.append(f"{rel}: contains {marker!r}")
    for target in re.findall(r"\]\(([^)]+)\)", t):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        local = (p.parent / target.split("#")[0]).resolve()
        if target.split("#")[0] and not local.exists():
            errors.append(f"{rel}: broken link -> {target}")
    for ref in re.findall(r"`((?:references|agents|scripts|docs|templates)/[^`]+)`", raw):
        if not (ROOT / ref).exists():
            errors.append(f"{rel}: referenced path missing -> {ref}")

print(f"checked {len(md_files)} markdown files under {ROOT}")
for w in warnings: print(f"WARN {w}")
for e in errors: print(f"FAIL {e}")
print("RESULT", "FAIL" if errors else "PASS", f"({len(errors)} errors, {len(warnings)} warnings)")
sys.exit(1 if errors else 0)
