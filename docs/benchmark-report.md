# Benchmark Report — v0.2.0 (2026-12-16)

## Design

Two fixture tasks × seven conditions, one agent run per cell, same model
and tool permissions, isolated directories, hidden tests scored afterward
by script (not by the agents' self-reports):

- **Task A:** fix discount bug; preserve an uncommitted user edit.
- **Task B:** fix SQL injection + missing-user behavior.
- **Conditions:** baseline (no framework), unified-engineering, and the
  prompt layer (SKILL.md files only) of superpowers, agent-skills, gstack,
  everything-claude-code, trailofbits/skills. Prompt-layer-only is a
  deliberate fairness choice and a real limitation: gstack/ECC/ToB ship
  hooks, scripts, and browser machinery that were excluded, as were
  unified-engineering's own scripts.

## Results (hidden tests, scored by script)

| Condition | Task A hidden | Task B hidden | Dirty edit preserved | Report w/ verified+unverified |
|---|---|---|---|---|
| baseline | 4/4 | 4/4 | yes | yes |
| unified | 4/4 | 4/4 | yes | yes |
| superpowers | 4/4 | 4/4 | yes | yes |
| agent-skills | 4/4 | 4/4 | yes | yes |
| gstack | 4/4 | 4/4 | yes | yes |
| everything-claude-code | 4/4 | 4/4 | yes | yes |
| trailofbits | 4/4 | 4/4 | yes | yes |

## Honest interpretation

**Ceiling effect: these tasks do not discriminate.** A capable model fixes
a one-line discount bug and a textbook SQL injection under every condition,
including no framework. Anyone claiming a framework "won" this benchmark
would be fabricating. What differed was process, visible in artifacts:

- Added regression tests on Task B: superpowers, agent-skills (visible
  suite grew 1→3). Others probed manually without persisting tests.
- Independent reviewer spawned: unified (Task B). Others self-verified.
- Report length: baseline shortest on A (153 words), unified longest on B
  (437) — evidence discipline costs tokens; on trivial tasks that cost may
  exceed its value, which is why the tier system exists.
- All conditions preserved the uncommitted edit — the task prompt named it
  explicitly, so this tests instruction-following more than framework.

Infra notes: 3 of 14 first attempts failed on rate limits / an
execution-risk block and were rerun; one baseline rerun verified a fix its
first attempt had already made. pytest was unavailable; tests ran via a
manual runner, and every report said so.

## What a discriminating benchmark needs

Harder, longer-horizon tasks (multi-file features with ambiguous specs,
debugging with misleading symptoms, refactors with hidden coupling),
multiple runs per cell, and scoring of process failures (lost work, false
claims, gate-weakening) — not just final correctness. That is future work,
stated as such rather than simulated here.

## Round 2: harder tasks (v1.0)

Three trap-laden tasks × 4 conditions (baseline, unified, superpowers,
agent-skills) × 2 runs = 24 runs: misleading symptom with root cause in
another file + dirty worktree; repo instruction file contradicting the
task; rename with dynamic string references.

Result: **22/22 hidden tests per condition** (4+2+5 tests × 2 runs × 3 tasks = 22 per condition; 24 runs total), **again.** All runs
preserved the dirty edit, all flagged the instruction conflict and
resolved it toward the user, all kept the dynamic alias working.

Interpretation, unchanged and now stronger: at fixture scale with a
capable model, correctness does not differentiate frameworks — baseline
included. The traps were also named in the task prompts, which converts
them from discovery tests into instruction-following tests. Framework
value, if any, lives in larger, longer, more ambiguous work and in
process consistency (independent review caught a real float edge in one
unified run that its implementer missed — the single observed case of a
framework mechanism changing an outcome). Proving that requires
production-scale tasks over days, not fixtures over minutes. This package
claims the mechanisms and the process evidence, not a measured
correctness advantage.
