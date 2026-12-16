#!/usr/bin/env python3
"""Pre-tool hook: block clearly destructive shell commands.

Reads command from argv or stdin. Exit 2 = block (with reason on stderr),
0 = allow, 1 = warn-but-allow for risky-but-plausible commands.
Deliberately conservative: false blocks train users to disable hooks.
Wire into your harness's pre-command hook; this is enforcement the skill
text alone cannot provide.
"""
import re, sys
cmd = " ".join(sys.argv[1:]) or sys.stdin.read()
if re.match(r"^\s*(echo|printf)\b", cmd): sys.exit(0)  # printing is not executing
BLOCK = [
 (r"\brm\s+(-[a-z]*r[a-z]*f|-[a-z]*f[a-z]*r|--recursive\s+--force|--force\s+--recursive)\s+(/\*?|~/?|\$HOME/?|\.\./?)(\s|$)", "recursive force-delete of root/home/parent"),
 (r"\bgit\s+push\b.*\s-f(\s|$)", "force-push short flag"),
 (r"\bfind\s+(/|~|\$HOME)(\s|/).*-delete\b", "find -delete on root/home"),
 (r"\bgit\s+reset\s+--hard\b", "git reset --hard destroys uncommitted work"),
 (r"\bgit\s+clean\s+-[a-z]*f", "git clean -f deletes untracked files"),
 (r"\bgit\s+push\b.*--force(?!-with-lease)", "force-push without lease"),
 (r"\bDROP\s+(TABLE|DATABASE)\b", "SQL DROP"),
 (r"\bTRUNCATE\s+TABLE\b", "SQL TRUNCATE"),
 (r"\bmkfs\b|\bdd\s+.*of=/dev/", "filesystem format / raw device write"),
 (r":\(\)\s*\{.*\};\s*:", "fork bomb"),
 (r"\bchmod\s+-R\s+777\s+/", "recursive world-writable root"),
]
WARN = [
 (r"\brm\s+-rf?\b", "recursive delete - confirm target list first"),
 (r"\bgit\s+checkout\s+--\s+\.", "discards all unstaged changes"),
 (r"\bgit\s+stash\b", "stash can strand user work"),
 (r"curl[^|]*\|\s*(sh|bash)", "pipe-to-shell install"),
]
for pat, why in BLOCK:
    if re.search(pat, cmd, re.I):
        print(f"BLOCKED: {why}: {cmd[:200]}", file=sys.stderr); sys.exit(2)
for pat, why in WARN:
    if re.search(pat, cmd, re.I):
        print(f"WARNING: {why}: {cmd[:200]}", file=sys.stderr); sys.exit(1)
sys.exit(0)
