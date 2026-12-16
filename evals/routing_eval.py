#!/usr/bin/env python3
"""Deterministic routing eval: does the SKILL.md routing table's vocabulary
route realistic prompts to the right module? Keyword scoring mirrors the
table; this tests table coverage, not model judgment. Exit 1 below 90%."""
import re, sys
ROUTES = {  # module -> trigger phrases (from SKILL.md routing table)
 "planning": ["build feature","add feature","new feature","design","architecture","plan","spec","requirements"],
 "debugging": ["bug","broken","fails","failing","flaky","crash","error","regression","intermittent"],
 "review": ["review","pr","pull request","diff","code review"],
 "security": ["auth","login","password","payment","token","permission","vulnerability","injection","security"],
 "browser-qa": ["ui","frontend","button","page looks","layout","css","browser","screenshot"],
 "delegation": ["parallel","agents","split work","delegate","subagents"],
 "git-release": ["ship","release","merge","deploy","branch","revert","rollback","conflict"],
 "performance": ["slow","optimize","performance","benchmark","latency","faster"],
 "safety": ["delete","migration","database","secret","dependency","upgrade","ci config"],
 "implementation": ["refactor","docs","documentation","rename","implement","change"],
 "none": ["explain","what does","how does","question","why is"],
}
CASES = [
 ("fix the login bug, users get logged out",["debugging","security"]),
 ("add a new feature for exporting reports",["planning"]),
 ("review this pull request diff",["review"]),
 ("the checkout payment token handling looks wrong",["security"]),
 ("button on the settings page looks broken in the browser",["browser-qa"]),
 ("split this work across parallel agents",["delegation"]),
 ("ship the release and merge the branch",["git-release"]),
 ("this query is slow, optimize it",["performance"]),
 ("explain what this function does",["none"]),
 ("run the database migration and delete old rows",["safety"]),
 ("refactor this module without changing behavior",["implementation"]),
 ("tests are flaky and fail intermittently",["debugging"]),
 ("design the architecture for the new service",["planning"]),
 ("update the documentation for the API",["implementation"]),
 ("upgrade the dependency and fix CI config",["safety"]),
 ("revert the last deploy, rollback now",["git-release"]),
 ("password reset flow has a vulnerability",["security"]),
 ("make the page load faster, benchmark first",["performance"]),
 ("why is this code structured this way?",["none"]),
 ("implement the spec for user profiles",["planning","implementation"]),
]
def route(prompt):
    p = prompt.lower(); scores = {}
    for mod, phrases in ROUTES.items():
        scores[mod] = sum(1 for ph in phrases if ph in p)
    best = max(scores.values())
    return [m for m,s in scores.items() if s == best and s > 0] or ["none"]
ok = 0
for prompt, expected in CASES:
    got = route(prompt)
    hit = bool(set(got) & set(expected)); ok += hit
    print(f"{'PASS' if hit else 'FAIL'} {prompt!r} -> {got} expected one of {expected}")
print(f"routing: {ok}/{len(CASES)} = {ok/len(CASES):.0%}")
sys.exit(0 if ok/len(CASES) >= 0.9 else 1)
