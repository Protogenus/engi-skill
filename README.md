# Unified Engineering — a coding-agent skill

A model-independent engineering workflow for coding agents: understand,
plan, implement, debug, review, secure, and deliver **verified** changes.
Synthesized from five open-source skill frameworks (see `SOURCES.md` and
`docs/traceability.md`), rewritten as one coherent system rather than a
concatenation. Version 1.0.0 — audited, live-scenario-tested, benchmarked (see
`docs/benchmark-report.md`); limitations in `docs/limitations.md`.

## Design in one paragraph

A lean core (`SKILL.md`, ~800 words) classifies each task into a risk tier
(T0 trivial / T1 standard / T2 consequential) and loads only the modules
that task needs. Ceremony scales with risk: a typo fix gets a check, not a
committee; an auth change gets a written plan, approval, security pass, and
independent review. Two rules never scale away: evidence over assertion, and
preserve the user's uncommitted work.

## Layout

```
SKILL.md                  core router, tiers, lifecycle, report format
references/               on-demand modules (planning, implementation,
                          debugging, review, security, browser-qa,
                          delegation, git-release, memory-context, safety, performance)
agents/roles.md           flexible roles, not permanent agents
templates/                plan, handoff, delivery-report templates
scripts/                  validate_package.py, preflight.py, install.py,
                          hooks/ (destructive guard, secret scanner)
evals/                    routing_eval.py
docs/                     comparison matrix, traceability, architecture,
                          limitations
tests/                    scenario suite + results
SOURCES.md                attribution and licenses
```

## Install

Agent Skills format: copy this directory into your agent's skills location,
e.g. `~/.claude/skills/unified-engineering/`, `.agents/skills/`, or your
harness's equivalent, keeping `SKILL.md` at the package root. For harnesses
without skill discovery, point the agent at `SKILL.md` from your project
instructions (`AGENTS.md` / `CLAUDE.md`): "For coding tasks, follow
unified-engineering/SKILL.md and load its references on demand."

Or use the installer: `python3 scripts/install.py ~/.claude/skills`
(`--dry-run` to preview, `--force` to overwrite).

Recommended enforcement wiring: `scripts/hooks/destructive_guard.py` as a
pre-command hook (exit 2 blocks), `scripts/hooks/secret_scan.py` pre-commit,
`scripts/preflight.py` at session start (exit 2 = dirty tree, 3 = could
not check). A skill alone cannot block a destructive command; hooks can
(see `references/safety.md`).

## Compatibility

No vendor-specific tools assumed. Multi-agent features degrade to
fresh-context self-review on single-agent harnesses. Scripts need Python
3.8+ stdlib only. Browser QA assumes *some* browser automation; the module
specifies evidence to collect, not a specific tool.

## Validate

```
python3 scripts/validate_package.py .
python3 scripts/preflight.py /path/to/your/repo
```
