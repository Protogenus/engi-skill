# Independent Code Review

## Purpose
Catch defects the implementer cannot see in their own work. Review is an attempt to refute the change, not to confirm it. A review that checked nothing is a failed review, not a clean one.

## When to load
Any T1+ change before delivery; T0 only if the diff touches shared code or the author requests it. Load again when receiving review feedback. For security-sensitive diffs, also load `security.md`.

## Procedure
1. **[All tiers] Start from the diff, not the summary.** Read the actual diff plus the acceptance criteria/spec. The implementer's description is a claim to verify, not evidence. Note files changed, lines added/removed, and anything in the diff the summary does not mention — unexplained changes are findings until explained.
2. **[All tiers] Establish blast radius.** For each changed function/API/schema, find callers and dependents. A locally correct change that breaks a distant caller is a defect. Check removed code: was anything depending on it, including tests, config, and docs?
3. **[T1+] Two separate verdicts, never merged.**
   - *Spec compliance:* does it do what was asked — all acceptance criteria, no missing cases, no unrequested scope?
   - *Code quality:* is it correct, maintainable, and safe — logic, error paths, edge cases, naming, duplication, test quality?
   A change can pass one and fail the other. Report both explicitly.
4. **[All tiers] Confidence threshold.** Report a finding only if you can state: `file:line`, the concrete failure scenario (inputs/state → wrong outcome), and why existing tests/guards do not catch it. If you cannot construct the scenario, downgrade it to a question or drop it. No style nitpicks unless they hide a bug; no speculative "consider refactoring" noise.
5. **[T1+] Reviewer independence.** T1+: verifier ≠ implementer — a subagent if available, else a fresh-context self-review pass where you re-read the diff cold and argue against it. The reviewer gets the diff and criteria, not the implementer's reasoning, to avoid anchoring.
6. **[T1+] Hunt AI-generated-code failure modes specifically:** plausible-but-invented APIs or flags; tests that assert the implementation rather than the requirement (tautological tests); error handling that swallows failures silently; copy-pasted blocks with one un-updated variable; happy-path-only logic; comments describing behavior the code does not have; dependencies added without need.
7. **[T2] Mutation spot-check.** Pick the riskiest logic, mentally (or actually, in a scratch copy) flip a condition or off-by-one a bound, and confirm a test fails. If no test catches the mutation, the test suite does not cover that logic regardless of coverage percentage — report it.
8. **[All tiers] Check the negative space:** deleted tests, weakened assertions, lowered thresholds, new suppressions/skips, to-do markers introduced, secrets or debug output left in. Weakening a gate to pass it is a blocking finding.
9. **[Receiving review] Verify each claim before acting.** Reproduce or trace every finding. Accept and fix what is real; push back with evidence on what is not — neither blind compliance nor reflexive defense. If a finding is real but out of scope, record it explicitly rather than silently dropping it.
10. **[T1+] Fix loop with a cap.** Implementer fixes, reviewer re-checks only the changed hunks plus regressions. Maximum 3 rounds (T2: 5). If still unresolved, stop looping: escalate to the user with both positions stated, or adjudicate by writing a failing test that settles the dispute. Endless polish rounds are a process failure.

## Gates
- No delivery at T1+ without both verdicts recorded.
- Blocking findings (correctness, security, data loss, broken criteria) must be fixed or explicitly accepted by the user — never silently waived by the implementer.
- Reviewer must name what was examined (files, callers, tests run). "Looks good" with no scope statement fails the gate.

## Rationalizations to reject
| Rationalization | Why it fails |
|---|---|
| "Tests pass, so review is redundant" | Tests encode the implementer's assumptions; review checks the assumptions. |
| "I wrote it carefully" | Authorship is exactly what blinds you; independence is the mechanism. |
| "Minor finding, not worth reporting" | If it has a failure scenario, report it; let severity triage decide. |
| "Reviewer is wrong, ignore it" | Verify the claim first; unexamined dismissal and unexamined acceptance are the same error. |
| "One more fix round will converge" | Past the cap, disagreement is information — escalate or settle with a test. |
| "Coverage is 90%, logic is covered" | Coverage measures execution, not assertion strength; mutation spot-checks tell the truth. |

## Evidence to report
Diff scope examined; both verdicts; findings with `file:line` + failure scenario + severity; commands run and observed output; fix rounds used; findings accepted/rejected with reasons; what was NOT reviewed (files, paths, environments).

## Structural deltas and verifier failure (v0.2)

Beyond line-level findings, check structural deltas in the diff: new
entrypoints, new data-flow paths from untrusted input, removed validation
or authorization calls, privilege-boundary changes. Each is a finding until
explained. If an independent reviewer/verifier fails to run (quota, auth,
timeout, rate limit), the review is *not done* — report the disposition and
retry or escalate; silence is not a pass. Fix-loop caps: 3 rounds (T1) /
5 rounds (T2), then adjudicate or escalate — same caps as delegation.md.

## Sources
Mechanisms adapted in original wording from: superpowers (dual-verdict review, fix-loop caps), gstack (confidence-gated findings), agent-skills (mutation check, anti-weakening), trailofbits/skills (refutation reviewers, coverage-bounded claims), everything-claude-code (review agents).
