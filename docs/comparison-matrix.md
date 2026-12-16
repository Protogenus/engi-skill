# Capability comparison: five source frameworks

Evidence base: text-only audits of pinned snapshots — gstack `f584113`, superpowers
`522986d`, everything-claude-code (ECC) `bf100d5`, addyosmani/agent-skills `57d90c8`,
trailofbits/skills `c8b8821`. Ratings judge the *shipped mechanism* (code, gates,
procedures), not README claims. **Strong** = dedicated, detailed, partly enforced.
**Adequate** = usable procedure, mostly prompt-only. **Weak** = incidental or thin.
**Absent** = searched, not present.

| Capability | GStack | Superpowers | ECC | Agent-Skills | Trail of Bits |
|---|---|---|---|---|---|
| Requirements discovery | Strong — office-hours, spec phases | Strong — triage, one-question flow | Weak — scattered PRD commands | Strong — interview-me, explicit-yes gate | Absent — starts from existing bug |
| Product thinking | Strong — CEO/scope review | Adequate — brainstorm tradeoffs | Weak — business skills, not product | Strong — idea-refine, Not-Doing list | Absent |
| Brainstorming | Strong — alternatives, kill criteria | Strong — sizing, spike exception | Weak — council prompt only | Strong — divergent/convergent lenses | Weak — tarot novelty only |
| Architecture design | Strong — eng plan review | Adequate — spec approaches section | Adequate — architect agents, prompt-only | Adequate — capability map, API, ADRs | Weak — context maps, sharp-edges |
| Technical specification | Strong — five-phase spec skill | Strong — design doc + builder check | Adequate — PRP templates | Strong — gated spec, delta specs | Adequate — verifies spec, doesn't author |
| Implementation planning | Strong — autoplan pipeline, gates | Strong — interfaces, global constraints | Adequate — orch-pipeline; blueprint thin | Strong — dependency graph, checkpoints | Weak — campaign plans only |
| Task decomposition | Adequate — crew lanes, slices | Strong — right-sized, testable tasks | Adequate — orch/multi/epic prompts | Strong — XS–XL, break >~5 files | Adequate — per-function/requirement fan-out |
| Parallel agents | Strong — captain, merge trains | Adequate — SDD sequential; parallel thin | Adequate — many prompts, prose state | Weak — review fan-out only, by design | Strong — workflow fan-out, refuters |
| Test-driven development | Absent — zero TDD skills | Strong — failing-test-first gate | Strong — workflow + guide agents | Strong — stack discovery, Prove-It | Weak — PBT/mutation, not TDD |
| Systematic debugging | Weak — QA fix loop only | Strong — four phases, hypothesis test | Weak — build resolvers, introspection | Strong — reproduce/localize/reduce triage | Adequate — patch pipeline, fp-check |
| Codebase exploration | Adequate — plan/review discovery | Adequate — recon embedded in skills | Adequate — onboarding, search-first | Adequate — context packing, source docs | Strong — audit-context, code graph |
| Refactoring | Weak — deslop report only | Weak — implicit in TDD refactor | Adequate — refactor-cleaner agent | Strong — simplification, behavior preserved | Weak — improver loop, fix-oriented |
| Code review | Strong — confidence + precision gates | Strong — dual verdict, capped loop | Adequate — 27 reviewers, prompt-only | Strong — five axes, doubt review | Strong — differential, refutation agents |
| Security auditing | Adequate — specialist checklist, hooks | Absent | Adequate — checklists, GateGuard hook | Adequate — hardening, threat model | Strong — SAST, variant, supply chain |
| Browser QA | Strong — Playwright, consent model | Absent — companion is mockups | Adequate — browser-qa prompt, MCP | Adequate — DevTools MCP required | Absent |
| Performance | Strong — benchmark, health score | Absent | Adequate — optimizer agent | Strong — measure-first, keep-or-revert | Weak — fuzz/mutation, not profiling |
| Documentation | Strong — generate + release audit | Weak — specs/plans only | Adequate — doc-updater agent | Strong — ADRs, drift detection | Weak — audit reports only |
| Git management | Strong — ship, merge queue, receipts | Strong — worktrees, finishing rules | Adequate — workflow + commit hooks | Strong — atomic commits, worktrees | Adequate — cleanup with human gates |
| Persistent memory | Strong — checkpoints, learnings, gbrain | Weak — per-plan ledger, deleted | Strong — vault, instincts, sessions | Weak — repo artifacts only | Weak — campaign ledgers/registries |
| Context management | Strong — lean preamble, checkpoints | Strong — ledger, file handoffs, size cap | Strong — budget/compact skills+hooks | Strong — hierarchy, restartable sessions | Adequate — progressive disclosure, slicing |
| Continuous learning | Adequate — learnings with prune | Weak — diagnosis exported as issues | Strong — confidence-weighted instincts | Weak — contributor eval ledger | Weak — maintainer evals only |
| Completion verification | Strong — tree-bound green verdict | Strong — evidence-before-claims gate | Strong — verification loop + hooks | Strong — DoD, constraint gates | Strong — zero-checked fails, coverage bounds |
| Release preparation | Strong — ship/land/canary flow | Adequate — finishing-branch menu | Adequate — orch commit gate | Strong — shipping, CI/CD, rollback | Weak — open-sourcing prep only |

## Reading the matrix

No source covers the lifecycle. Each is a partial system with a distinct center of
gravity, and the gaps are complementary rather than overlapping:

- **GStack** is the only one with real machinery across product → plan → QA → ship:
  generated skills, hooks, a browser stack, merge trains. It has no TDD, no systematic
  debugging, and no standalone security audit. Implementation discipline between plan
  and QA is assumed, not taught.
- **Superpowers** is a small, coherent delivery pipeline (15 skills, ~24k words) whose
  innovation is compulsion plus context engineering: bootstrap injection, file-based
  handoffs, a compaction-surviving ledger, capped review loops. It has no security,
  browser QA, performance, refactoring, docs, release, or long-term memory.
- **ECC** has the broadest catalog (328 canonical skills) and the strongest implemented
  hooks/memory (fact-forcing gate, instinct learning, memory vault, manifest installer),
  but prompt quality is uneven, ~70% of its 1,092 SKILL.md files are mirrors or
  translations, and roughly a third of the catalog is non-engineering.
- **Agent-Skills** is the most uniform prompt pack: lint-enforced skill anatomy,
  anti-rationalization tables, a genuinely original quality-bar contract skill, and the
  best skill-evaluation system (structural, routing, behavioral tiers). It is
  deliberately anti-multi-agent for implementation and has no memory system.
- **Trail of Bits** has the strongest verification discipline anywhere in the set —
  refutation agents, sealed evidence, coverage-bounded claims, zero-items-checked
  treated as failure — but it only hunts and verifies. There is no front half: no
  requirements, architecture, planning, TDD, browser QA, or release.

A second axis cuts across every rating: **implemented versus prompt-only**. GStack,
ECC, and Trail of Bits ship executable machinery — hooks, generators, scanners,
workflow code, validators — so some of their guarantees hold even when the model is
careless. Superpowers and Agent-Skills are almost entirely prose: their gates are
exactly as strong as model compliance, with narrow exceptions (bootstrap injection,
plan-artifact scripts, a quality-gate script, eval tooling for the pack itself).
Neither extreme is sufficient alone. Implemented machinery couples to one harness's
hook and workflow APIs and expands the trust surface of installing the package;
pure prose is portable but unenforced. The unified design therefore pairs each
discipline with the cheapest deterministic check that can back it, and requires the
final report to state which enforcement was actually present — so a prompt-only run
is never dressed up as a mechanically verified one.

## Unique capabilities worth preserving

1. GStack: scale gates (small-change fast path, inline-vs-army review), destructive-
   command and edit-boundary hooks with fail-closed behavior, tree-bound verification
   verdicts, exact-head ship receipts, browser look-vs-act consent, lean checkpoints
   with reversals and provenance.
2. Superpowers: task-size triage before ceremony, spec/plan formats with global
   constraints and per-task interfaces, dual-verdict review with a capped fix loop and
   adjudication, ledger-based recovery after compaction, never-delete-uncommitted-work
   finishing rules, description-as-trigger-only authoring.
3. ECC: fact-forcing pre-edit gate, config-protection and no-verify blocking hooks,
   size classifier with two human gates, confidence-weighted project-scoped learning,
   memory trust boundaries (recalled memory is untrusted evidence), hook profiles and
   install consent.
4. Agent-Skills: quality bar as a reviewed contract with anti-weakening diff watch and
   prove-the-gate-on-a-deliberate-violation, orchestration restraint (depth ≤1,
   personas never invoke personas), routing/behavioral evals, metric honesty
   (unmeasured labeled unmeasured), documentation-drift detection.
5. Trail of Bits: independent refutation so a finding's author never certifies it,
   variant search after any fix, three-valued verdicts (clean/flagged/unassessable),
   schema-validated handoff records, deterministic measurement separated from model
   judgment, approval gates scaled to irreversibility.

## Duplicates

Review, TDD, planning, git workflow, and verification are implemented three to five
times with incompatible severity taxonomies, triggers, and completion rules. Memory is
implemented four ways (checkpoints, ledgers, vaults, artifacts). Anti-rationalization
tables appear in three sources. Duplication inside repos is also severe: ECC mirrors
skills per harness and locale; Agent-Skills triplicates commands and copies shared
references into skills; GStack re-renders skills per host/model. Managed duplication
(generation + drift checks) works; hand-adapted near-copies drift, and all three repos
show stale references proving it.

## Conflicting instructions

- **Autonomy:** Superpowers' continuous execution with four stop conditions vs
  Agent-Skills' user-driven pipeline and turn-stopping gates vs ECC's three coexisting
  postures (proactive spawning, human gates, autonomous loops) with no precedence.
- **Parallelism:** SDD forbids parallel implementers; ECC and GStack encourage lanes;
  Agent-Skills forbids parallel implementation entirely. The distinction that matters —
  independent write surfaces — is only mechanized by GStack lanes and ToB workflows.
- **Absolutes:** delete-code-written-before-test, universal 80% coverage, immutability
  always, mandatory skill check at 1% applicability. Each collides with another
  source's exemptions, and none states a precedence rule.
- **Commit policy:** commit-per-slice vs commit-only-if-authorized vs commit-confirmation
  gate, sometimes within one repo.

## Weak or outdated practices

Transcript-marker completion contracts (gameable), cipher-compressed preambles,
always-on telemetry/logging defaults, driving a real signed-in browser as the default
path, auto-running install commands in fresh worktrees, unpinned `@latest` tool
installs, mandated tool installation with manual fallback forbidden, model-name
loadout rungs and pinned Claude model aliases (rot quickly), asserted thresholds
(coverage, pyramid ratios, health-score weights) without evidence, and catalog breadth
as a substitute for depth (business/media/homelab skills, tarot).

## Gaps none of them fill

A risk-scaled router that loads only relevant procedures; parallel implementation with
file-ownership isolation outside one vendor's workflow tool; mechanical enforcement
that degrades honestly when hooks are unavailable; cross-model behavioral evals;
token budgeting as a mechanism rather than advice; database-migration and
backward-compatibility procedure; prompt-injection handling for untrusted repo
instructions as a first-class gate. The unified framework targets exactly these seams.
