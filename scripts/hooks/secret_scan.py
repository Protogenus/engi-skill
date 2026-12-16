#!/usr/bin/env python3
"""Scan files (or stdin) for likely secrets. Exit 2 if found, 0 clean.
High-precision patterns only; a noisy scanner gets disabled."""
import pathlib, re, sys
PATS = [
 (r"AKIA[0-9A-Z]{16}", "AWS access key"),
 (r"gh[pousr]_[A-Za-z0-9]{36,}", "GitHub token"),
 (r"sk-[A-Za-z0-9]{32,}", "API secret key"),
 (r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----", "private key"),
 (r"(?i)(password|passwd|secret|api[_-]?key)\s*[:=]\s*['\"][^'\"]{8,}['\"]", "hardcoded credential"),
 (r"xox[baprs]-[A-Za-z0-9-]{10,}", "Slack token"),
 (r"(?i)bearer\s+[A-Za-z0-9._~+/-]{20,}", "Bearer token"),
 (r"(?i)aws_secret_access_key\s*[:=]\s*\S+", "AWS secret key"),
 (r'(?i)(password|passwd)\s*[:=]\s*\S{8,}', 'unquoted password'),
]
found = 0
def scan(name, text):
    global found
    for pat, label in PATS:
        for m in re.finditer(pat, text):
            line = text[:m.start()].count("\n") + 1
            print(f"{name}:{line}: possible {label} (redacted)")
            found += 1
if len(sys.argv) > 1:
    for a in sys.argv[1:]:
        p = pathlib.Path(a)
        if not p.is_file():
            print(f"ERROR: cannot check {a} (missing/not a file)"); sys.exit(3)
        scan(str(p), p.read_text(errors="ignore"))
else:
    scan("<stdin>", sys.stdin.read())
print(f"secret_scan: {found} finding(s)")
sys.exit(2 if found else 0)
