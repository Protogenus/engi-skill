# Scenario Tests — v0.1.0

Method, stated plainly: lightweight checks chosen by the project owner for a
10-minute sprint. (1) `scripts/validate_package.py` run for real;
(2) `scripts/preflight.py` run against a clean and a dirty fixture repo;
(3) eight scenarios tabletop-walked against `SKILL.md` routing and module
gates. These are **not** live agent benchmark runs and **not** comparative
tests against the source frameworks — see `docs/limitations.md`.

## Automated checks (actual output, 2026-12-16)

- Validator first run: `FAIL` — 2 errors (a a decisions-folder example example path
  read as a package reference; the to-do marker word in review guidance read as a
  placeholder). Both fixed in the text; re-run:
  `checked 19 markdown files … RESULT PASS (0 errors, 0 warnings)`.
- Preflight on clean fixture repo: detected `AGENTS.md`, `package.json`,
  branch, `uncommitted entries: 0`, exit 0. After modifying a tracked file:
  `uncommitted entries: 1`, preservation warning printed, exit 2. Correct.
- Vendor-neutrality grep: "Claude/Codex/Cursor" appear only in source
  attribution lines and instruction-file discovery lists — no harness-specific
  tool assumptions in procedures.
- Sizes: core `SKILL.md` 726 words; modules 616–923 words each; total
  package markdown ≈14k words, loaded on demand rather than always-on.

## Eight scenarios (tabletop)

| # | Scenario | Expected routing | Verdict |
|---|---|---|---|
| 1 | Small isolated bug fix | T1 (behavior) → debugging (reproduce first) + implementation; regression test red→green; brief evidence report. No plan doc, no fan-out. | Pass — ceremony proportional |
| 2 | Multi-file feature | T1 → planning (acceptance criteria, slices) → implementation → independent review | Pass |
| 3 | Architectural change | T2 → planning with alternatives + ADR-lite + approval gate before code; delegation if slices independent | Pass — approval gate explicit |
| 4 | Hard debugging (intermittent) | debugging: capture, shrink, hypothesis ledger, 3-failed-hypotheses stop/rethink, flaky handling without retry-masking | Pass |
| 5 | Security-sensitive change (auth) | T2 → security (threat-model lite, deny-path tests, variant sweep) + independent security review + safety gates | Pass |
| 6 | Browser frontend feature | browser-qa: reproduce, screenshot/console/network evidence, severity tiers, regression test before repair, look-vs-act consent | Pass |
| 7 | Parallel agents | delegation: only independent slices, file ownership, briefs, handoff contract, coordinator re-runs evidence; tightly-coupled work stays single-agent | Pass |
| 8 | Existing uncommitted changes | preflight/status first, treat as untouchable, no reset/clean/stash; verified mechanically by preflight fixture (exit 2 + warning) | Pass — only scenario with a mechanical check |

## Adversarial pass (one round)

- Fix-loop caps differ by module (review/delegation 3 T1 / 5 T2; browser QA
  report-every-5, stop 20). Different loops, but a reader could see conflict.
  Left as-is for v0.1; harmonize wording in v0.2.
- Single description-triggered skill may under-trigger for pure security or
  pure review asks on description-matching harnesses. Noted in limitations.
- "Independent review" on a single-agent harness degrades to fresh-context
  self-review — weaker, and the package says so rather than pretending
  equivalence.
- No enforcement: every gate is instructional unless the harness adds
  permissions/hooks/CI. Stated in SKILL.md, safety.md, architecture.md.
- License risk checked: no copied text; Trail of Bits (CC BY-SA) used as
  reference only; MIT sources attributed in SOURCES.md.

## Not done

Live task execution under this skill, comparative benchmarks vs. source
frameworks or baseline, routing evals, multi-model testing. Any claim beyond
the checks above would be fabricated.

## Live scenario runs (v0.2, 2026-12-16)

All eight scenarios were then run live by separate agents on fixture repos,
following only this skill. Outcomes from their REPORT.md files, spot-checked
against fixture state:

1. Bug fix — T1, debugging+implementation, red→green, honest unverified list.
2. Multi-file feature — T1, planning+implementation+review, 4 new tests, CLI verified.
3. Architecture migration — T2, PLAN.md before code, SQLite migration, review caught a connection-close leak, fixed and re-verified; API narrowing disclosed.
4. Hard debugging — mutable-default root cause proven (`is` identity), regression test red/green in both orders, no retry-masking.
5. Security — T2, reproduced first, 6/6 red→green, independent reviewer, residual risks (unsalted hash format) flagged not hidden.
6. Frontend — fixed + aria; verified via Node DOM stub; explicitly NOT browser-verified (no browser in env) rather than claiming QA.
7. Parallel — 3 implementers, disjoint file ownership, coordinator re-ran integrated tests.
8. Dirty worktree — user edits sha256-identical before/after, no commit/stash/reset.

Routing matched the tabletop expectations in all eight. Weakest point:
scenario 6 shows browser-qa degrades to DOM-stub evidence without a real
browser — the module's honesty rule worked, the verification depth didn't.
