# Debugging

Find the cause before changing code: reproduce, isolate, hypothesize, test the hypothesis, then fix once.
Speculative patching converts one bug into several and destroys the evidence needed to find the real one.

## When to load

Any bug, test failure, or unexpected behavior at T1/T2, and whenever a fix attempt has already failed once. T0 typos with obvious cause: fix and verify directly.

## Procedure

1. **Capture the failure exactly. [all tiers]** Error message, stack trace, inputs, environment, version/commit, frequency (always / intermittent / once). Read the whole error before theorizing; the answer is often literally in it. Check recent changes to the implicated area — regressions usually have an author and a date.
2. **Reproduce reliably. [T1+]** Smallest script, test, or command that triggers it on demand. Shrink inputs until removing anything makes it pass. If you cannot reproduce, gather more evidence (logs, telemetry, user environment) instead of guessing; an unreproduced bug gets instrumentation and monitoring, not a patch.
3. **Isolate. [T1+]** Bisect over time (`git bisect (only on a clean tree or in a separate worktree — never
   checkout/revert over uncommitted user work)` or manual checkout of known-good points), over inputs (half the data/config), and over components (stub boundaries, run layers separately). Compare against a working example: what differs between the passing and failing case is your suspect list.
4. **Keep a hypothesis ledger. [T1+]** Written list, however brief: hypothesis → prediction ("if true, X will show Y") → test → result. One hypothesis at a time; change one variable per experiment. Instrumentation (logs, breakpoints, assertions at boundaries) is an experiment, not a fix — remove or keep deliberately, and never log secrets or credentials while doing it.
5. **Trace data flow backward. [T2 or elusive T1]** From the wrong output, walk inputs upstream to the first point where reality diverges from expectation. That point, not the crash site, is where the cause lives. Validate assumptions at each boundary rather than trusting them.
6. **Distinguish root cause from symptom. [all tiers]** Ask "why" until the answer is a mechanism you can change, not a restatement of the failure. Null-checking the crash site when the real bug is a producer emitting nulls is a symptom patch; acceptable only as a labeled mitigation with the root cause filed.
7. **Fix minimally, with a regression test. [T1+]** The reproduction from step 2 becomes a test that fails before and passes after — verify both directions (temporarily revert the fix; the test must fail). One fix per cause; if the fix grows tendrils, you may have the wrong cause.
8. **Check for variants. [T2]** Search for the same pattern elsewhere (same API misuse, same missing validation) and report or fix per scope. One instance found by accident implies siblings.
9. **Verify independently. [T1+]** Verifier (subagent if available, else fresh-context self-review) tries to refute: re-run reproduction, probe adjacent edge cases, confirm the regression test actually guards the cause.

## Stop rules

- **Three failed hypotheses/fixes:** stop patching. Re-read the evidence, question the framing ("is this the component I think it is? is the test itself wrong?"), and escalate to the user with the ledger if the next step is architectural. Repeated failed fixes are data: the model of the system is wrong.
- **No reproduction after honest effort:** do not ship a speculative fix as "the fix." Ship instrumentation/mitigation labeled as such, with what evidence would confirm the cause.
- **Flaky/polluter tests:** a test that passes alone and fails in suite (or vice versa) indicates shared state, ordering, time, or resource leakage. Bisect the suite to find the polluter; fix isolation (state reset, fixtures, clock control) rather than adding retries or sleeps. Retry-until-green is weakening, not fixing.
- **Environment suspicion:** verify versions, config, and data before rewriting code to match a broken environment.

## Gates

- **No-fix-without-cause gate [T1+]:** no production change until the ledger contains a hypothesis that predicted an observed result. Emergency mitigation is allowed if labeled mitigation, with root-cause work explicitly remaining.
- **Evidence-destruction gate:** do not clear logs, reset state, or "try reinstalling" before capturing the failure state, unless the user directs it.

## Rationalizations to reject

| Excuse | Reality |
|---|---|
| "I see the bug, it's obviously this line." | Obvious-looking causes are the most common wrong ones. Predict, then test. |
| "Try this fix, see if it helps." | Shotgun changes destroy evidence and stack side effects. One variable at a time. |
| "It works on my machine." | Then the difference between machines is the bug report. Find it. |
| "Add a retry/sleep, it's flaky." | Flakiness is a cause with a name: shared state, race, clock. Find and fix it. |
| "The test is wrong, delete it." | Possibly — prove it against the specification first; deleting evidence is not debugging. |
| "Fixed" (reproduction never re-run). | Checked nothing = failure. Show before/after output. |

## Evidence to report

Reproduction command and observed failure; hypothesis ledger summary (including dead ends); root cause in one sentence; fix diff scope; regression test red→green proof; variants checked; what remains unverified or unreproduced.

## Flake ledger (v0.2)

Flaky tests go on a ledger: test, failure signature, frequency, owner,
expiry. Reruns have a budget (e.g. 2) and every rerun is recorded; a pass
after rerun is reported as flaky-pass, not pass. Quarantine only with
owner + expiry + approval — never as a silent skip.

Sources: mechanisms adapted in original wording from Superpowers (systematic debugging, polluter bisection), Addy Osmani agent-skills (debugging and error recovery), Trail of Bits skills (variant analysis, refutation-style verification — referenced, not copied). See SOURCES.md.
