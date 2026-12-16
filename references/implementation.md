# Implementation

Make the smallest controlled change that satisfies the acceptance criteria, verified incrementally as you go.
Match the codebase you are in, not the codebase you wish you were in.

## When to load

Any code change at T1/T2. T0: apply directly, still run the narrowest relevant check.

## Procedure

1. **Start from a known state. [all tiers]** Record working-tree status before editing. Preserve uncommitted user work: never stash, reset, checkout-over, or reformat files outside your task scope. If isolation is needed, use a separate branch/worktree rather than disturbing the user's tree.
2. **Reproduce first for bugs. [T1+]** Before fixing, demonstrate the failure: failing test, script, or command with observed output. A fix for an unreproduced bug is a guess; if reproduction is impossible, say so and load `debugging.md` instead of patching on suspicion.
3. **Test-first where it pays. [T1+]** Default for behavior changes and bug fixes: write the failing test, watch it fail for the right reason, implement minimally, watch it pass, refactor with tests green. Assert real behavior, not mock choreography; mock only at slow/external boundaries.
   - **TDD not required:** throwaway spikes (labeled as such), pure config/data changes, generated code (test the generator/inputs), exploratory UI where criteria are visual (use browser QA evidence instead), and characterization of legacy behavior you are not changing. State which exemption applies; "it was faster" is not one.
4. **Slice commit-sized. [T1+]** Each slice leaves the tree working: compiles, relevant tests pass, one logical change. If a slice cannot be verified independently, it is too big or wrongly cut. Commit per slice only if the user/repo convention wants commits; never commit unrelated user changes swept in by broad staging.
5. **Follow local conventions. [all tiers]** Naming, error handling, logging, file layout, dependency choices: copy the surrounding code's patterns even when you would choose differently. Deviation needs a reason tied to the acceptance criteria, stated in the report. Do not reformat untouched code.
6. **Dependency discipline. [T1+]** Prefer the standard library and existing dependencies. Adding a dependency is a T2-flavored decision: justify it (what it saves, maintenance/license/security posture, version pinning), get approval if it is heavyweight or network-facing, and never install from unpinned `@latest`-style references in committed config. Removing a dependency you made unused is part of the change.
7. **Anti-weakening rule. [all tiers]** Never make checks pass by lowering the bar: no reduced coverage/thresholds, skipped or deleted tests, added suppressions, loosened lint/type rules, or widened tolerances — unless that weakening is itself the approved change, called out explicitly. If a gate seems wrong, stop and raise it; silently editing the gate is falsifying evidence.
8. **Verify incrementally. [all tiers]** After each slice run the narrowest relevant check (targeted test, typecheck, lint on touched files); run the broader suite at the end, scaled to tier and suite cost. Read actual output and exit codes. A check that ran zero tests is a failure, not a pass.
9. **Keep scope. [all tiers]** Fix what the criteria cover. Adjacent problems get noted in the report, not silently fixed — except a trivial, obviously-correct fix in code you already touched, flagged as such. Scope creep is how reviewable diffs become unreviewable.
10. **Hand off for independent verification. [T1+]** Implementer does not certify own work. Provide diff, criteria, and evidence to a verifier (subagent if available, else fresh-context self-review pass) whose job is to refute: find unmet criteria, untested paths, regressions.

## Gates

- **Destructive-action gate:** deletions, migrations, force operations, anything irreversible or externally visible needs explicit approval naming that action — plan approval counts only if the action was listed.
- **Weakening gate:** any diff touching test thresholds, skip markers, suppressions, or gate config stops for explicit justification (step 7).
- **Red-suite gate:** do not stack new slices on a failing suite you caused; fix or revert the slice first. Pre-existing failures are reported by name, not absorbed.

## Rationalizations to reject

| Excuse | Reality |
|---|---|
| "Test after; I know what it should do." | Then the test will encode what you built, not what was required. |
| "This refactor is behavior-preserving, no tests needed." | That claim is exactly what tests exist to check. |
| "Just lower the threshold, it's close enough." | That is the anti-weakening violation. Raise it openly or meet the bar. |
| "While I'm here, I'll clean up these other files." | Unreviewable diff, entangled user work, hidden regressions. Note it instead. |
| "The library does it better than hand-rolling." | Maybe. Justify, pin, and get approval proportionate to the footprint. |
| "Tests pass" (suite ran 0 tests / wrong command). | Checked nothing = failure. Show command and observed output. |

## Evidence to report

Files changed and why; reproduction evidence for bugs; tests added and their red→green result; commands run with outcomes (including pre-existing failures by name); dependencies added/removed; any gate/config touched; what was not verified and why.

## Test value and downstream regression (v0.2)

Coverage percentage is not proof. Each test should be able to fail for a
real defect; tautological or mock-only tests get fixed or retired through
an explicit path (state why, what replaces the protection), never silently
deleted to green a suite. When changing shared code, keep a downstream
ledger: known consumers, which were checked, which remain unverified —
unverified edges block a 'done' claim at T2.

Sources: mechanisms adapted in original wording from Superpowers (TDD, executing-plans), Addy Osmani agent-skills (incremental implementation, constraint anti-weakening), Everything Claude Code (verification loop), GStack (scale gates). See SOURCES.md.
