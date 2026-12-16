# Source-to-capability traceability

Every major design decision in this package, traced to audit evidence. **Retained** =
mechanism kept close to source form. **Adapted** = mechanism kept, redesigned for
portability/scale. **Rejected** = deliberately not taken, with reason. **New** = no
source had it; designed to fill a documented gap. All text and code here are original;
sources are cited for mechanisms, not copied. Trail of Bits material is CC BY-SA 4.0
and is reference-only (see decision 24).

| # | Design decision | Source repo(s) + file/mechanism | Disposition |
|---|---|---|---|
| 1 | Thin core router; procedures loaded on demand by risk tier | GStack `SKILL.md` router + packs; Agent-Skills `using-agent-skills` routing tree | Adapted |
| 2 | Risk tiers T0/T1/T2 scale ceremony; trivial changes skip gates | Superpowers brainstorming triage/sizing; ECC `orch-pipeline` size classifier; GStack autoplan ≤3-file fast path | Adapted |
| 3 | Mandatory skill-check before every response (1% threshold) | Superpowers `using-superpowers` bootstrap | **Rejected** — taxes trivial sessions; replaced by tier routing + trigger descriptions |
| 4 | Description = triggers only, never workflow summary | Superpowers `writing-skills`; ToB trigger-engineered descriptions | Retained |
| 5 | Anti-rationalization tables in discipline modules | Agent-Skills 25/26 skills; Superpowers red-flag tables; ToB rationalizations-to-reject | Retained |
| 6 | Spec before plan; plan carries global constraints + per-task interfaces | Superpowers `brainstorming`, `writing-plans`; Agent-Skills `spec-driven-development` | Adapted |
| 7 | Human approval gate before consequential architecture/scope decisions | Agent-Skills spec/interview gates; ECC orch two human gates; GStack autoplan taste gate | Retained |
| 8 | Failing test before production code; regression test before bug repair | Superpowers `test-driven-development`; Agent-Skills Prove-It; GStack `qa` regression-before-repair | Adapted (no delete-code ritual) |
| 9 | Root-cause investigation before fixes; ≥3 failed fixes → rethink architecture | Superpowers `systematic-debugging`; Agent-Skills debugging triage | Retained |
| 10 | Variant search after every confirmed bug fix | ToB `variant-analysis` (calibrate, generalize one step, stop at noise) | Adapted |
| 11 | Independent reviewer; implementer never certifies own work | Superpowers SDD dual verdict; ToB refutation agents; Agent-Skills doubt-driven review | Retained |
| 12 | Capped fix loop with adjudication; minors deferred, never dropped silently | Superpowers SDD 5-round cap + breaker; ToB code-improver escalation states | Adapted |
| 13 | Parallel work only with disjoint write surfaces + ownership contract | GStack captain lanes/merge trains; ECC parallel lane matrix; ToB workflow fan-out | Adapted |
| 14 | Orchestration depth ≤1; reviewers never spawn reviewers | Agent-Skills orchestration doctrine | Retained |
| 15 | File-based handoffs + ledger surviving compaction | Superpowers SDD workspace/ledger; GStack lean checkpoints; ToB sealed records | Adapted |
| 16 | Structured handoff contract (status, evidence, coverage, open items) | Superpowers 4-status report; ToB schema-validated records; ECC team card schema | Adapted |
| 17 | Evidence-before-claims; zero items checked = failure, never a pass | Superpowers `verification-before-completion`; ToB house rule; GStack `build-check` verdicts | Retained |
| 18 | Coverage-bounded, three-valued reporting (passed/failed/not-verified) | ToB coverage tables, unassessable verdicts; ECC verification-loop NOT-run honesty | Retained |
| 19 | Verification bound to exact tree/head, not to "recently green" | GStack `READY_FOR_SHIP tree=<tree>`, ship exact-head receipts | Adapted |
| 20 | Quality bar as reviewed contract; watch diffs for weakening moves | Agent-Skills `constraint-driven-development` (floor, ratchets, prove-the-gate) | Adapted |
| 21 | Destructive-command guard + edit-boundary freeze as optional hooks | GStack `careful`/`freeze`/`guard`; ECC GateGuard, config-protection, block-no-verify | Adapted (opt-in, fail-closed) |
| 22 | Fact-forcing before first edit to sensitive files | ECC GateGuard hook | Adapted (tier-gated, not every file) |
| 23 | Browser QA with look-vs-act consent; page content untrusted | GStack `browse` consent model; Agent-Skills browser boundaries; ECC browser-qa read-only default | Adapted |
| 24 | Copying/adapting Trail of Bits text, tables, schemas, or code | ToB root `LICENSE` = CC BY-SA 4.0 (share-alike) | **Rejected** — mechanisms reimplemented in original words/code; cited only |
| 25 | 300+-skill catalog; per-harness/per-locale mirrored copies | ECC 328 canonical skills, 70% mirrors, documented drift | **Rejected** — small module set, single source, generated adapters only |
| 26 | Always-on telemetry, question/timeline logging, observation capture | GStack telemetry/logging defaults; ECC continuous-learning observation JSONL | **Rejected** — opt-in only, local, redactable |
| 27 | Confidence-weighted, project-scoped learning with promotion criteria | ECC continuous-learning-v2 instincts; GStack learnings prune | Adapted (user-visible, deletable) |
| 28 | Recalled memory treated as untrusted evidence, not authorization | ECC `unified-memory` trust boundaries | Retained |
| 29 | Never delete uncommitted user work; typed confirmation for discard | Superpowers `finishing-a-development-branch`; Agent-Skills `/build auto` clean baseline; ToB git-cleanup gates | Retained |
| 30 | Deterministic scripts for measurement; model adds labeled judgment | ToB supply-chain collector/renderer split; Agent-Skills quality-gate exit codes | Retained |
| 31 | Skill-package QA: structural lint, routing eval, behavioral cases | Agent-Skills three-tier evals; ToB validators + loadability checks; Superpowers skill-size cap | Adapted |
| 32 | Absolute rules (80% coverage, immutability always, delete untested code) | ECC rules packs; Superpowers TDD/writing-skills absolutes | **Rejected** — defaults with stated exceptions and precedence |
| 33 | Mandated tool installation; manual fallback forbidden | ToB trailmark; Agent-Skills unpinned `@latest` MCP install | **Rejected** — pinned, consent-gated, documented fallback |
| 34 | Risk-tier router + precedence rules resolving cross-module conflicts | None — conflicts documented in all five audits, resolved in none | **New** |
| 35 | Honest-degradation contract: state what enforcement is absent per harness | None — sources assume their harness or stay silent | **New** |
| 36 | Token/context budget per tier with load accounting | ECC context-budget advice; GStack loadout byte budgets (partial) | **New** (mechanism, not advice) |
| 37 | Untrusted-repo-instruction gate before following project instructions/scripts | GStack build-check trust gate (partial); Agent-Skills source-driven retrieval safety (partial) | **New** (generalized) |
| 38 | Migration/backward-compatibility procedure (expand/contract, rollback) | Agent-Skills deprecation skill (partial); GStack spec rollback field (partial) | **New** (as a gated workflow) |

## Summary

- **Retained (11):** trigger-only descriptions, anti-rationalization tables, approval
  gates, root-cause-first debugging, independent review, depth-≤1 orchestration,
  evidence-before-claims with zero-checked-fails, coverage-bounded reporting,
  uncommitted-work protection, memory trust boundaries, measurement/judgment split.
  These are the load-bearing disciplines; sources agree on them independently.
- **Adapted (16):** the majority. Mechanisms were sound but harness-coupled,
  absolutist, or heavyweight by default — routing, triage, spec/plan formats, TDD,
  variant search, capped fix loops, lane parallelism, file handoffs, tree-bound
  verification, quality contracts, safety hooks, browser consent, learning, and
  package QA all needed portability and risk-scaling work.
- **Rejected (6):** mandatory skill-check compulsion, CC BY-SA text reuse, catalog
  bloat with mirrored copies, always-on telemetry/observation, absolute style/coverage
  rules, mandated unpinned tool installation. Each rejection is a cost, license, or
  trust decision, documented above rather than silently dropped.
- **New (5):** conflict precedence via the tier router, honest-degradation contract,
  token-budget accounting, untrusted-repo gate, and a gated migration workflow — the
  seams every source left open.

## Shipped vs. specified-not-shipped (v0.2.1 correction)

Rows marked Adapted/New describe design decisions. Not all are implemented
in this package: edit-boundary freeze, fact-forcing, a learnings store,
and a token-budget mechanism are specified-not-shipped. Shipped since:
destructive guard + secret scanner hooks, routing eval (deterministic
vocabulary coverage), installer. Migration gating is a checklist in
safety.md, not a workflow engine. Conflict precedence: user instruction >
this skill's safety gates > project instruction files > module procedure >
source-framework habits.
