# Browser QA

## Purpose
Verify user-facing behavior in a real browser, with captured evidence — not by reading frontend code and imagining the result. If it was not observed in a browser, it was not verified.

## When to load
Any change to UI, routing, forms, client state, or browser-visible behavior (T1+). T2 when the flow involves auth, payments, or destructive actions. Skip for backend-only changes with no browser surface — and say so in the report.

## Procedure
1. **[All tiers] Reproduce first.** Before fixing or verifying, load the affected page/flow and observe the current behavior. For bug fixes, capture the failure (screenshot + console) before changing code; a fix for an unreproduced bug is a guess.
2. **[All tiers] Define the check list from acceptance criteria.** Each criterion becomes an observable browser check: navigate, act, assert visible state. Include at least one unhappy path (invalid input, empty state, error response, slow/failed network) per flow.
3. **[All tiers] Capture three evidence channels:** screenshots of key states (before/after), browser console (errors/warnings — a clean-looking page with console errors is not clean), and network activity (failed requests, unexpected calls, payloads leaking data). Record viewport size and browser used.
4. **[T1+] Severity tiers for findings.** *Blocker:* flow cannot complete, data loss, crash, security exposure. *Major:* wrong result, broken state, inaccessible core action. *Minor:* cosmetic, alignment, copy. Fix blockers and majors before delivery; minors are reported and fixed or explicitly deferred by the user.
5. **[T1+] Regression test before repair.** When QA finds a bug, write or identify an automated test (unit/integration/e2e as fits the project) that fails on the bug before fixing it, where the project has test infrastructure. Then fix, watch it pass, and re-run the browser check. Browser-only fixes with no regression guard will recur.
6. **[All tiers] Fix caps.** Batch findings, fix in severity order, re-verify after each batch. Pause and report to the user after every 5 fixes; hard stop at 20 fixes in one QA pass (T2: 10) — beyond that, the problem is scope or design, not polish, and continuing without re-planning wastes effort and risks regressions.
7. **[T1+] Accessibility basics.** Keyboard-only traversal of the flow (visible focus, logical order, no traps), form labels associated with inputs, sufficient contrast, images/icons with text alternatives, and status changes announced or at least visible. Run the project's a11y tooling if present; otherwise do the manual checks and say which.
8. **[All tiers] Look-vs-act consent.** Observing (loading pages, screenshots, reading console/network) is low-risk. Acting — submitting forms, clicking destructive or state-changing controls, anything in a signed-in real account, purchases, sending messages — requires explicit user approval for that action, in that environment. Prefer local/staging/test accounts; never QA against production data by default. Preserve the user's session and data; do not clear storage, log out, or reset state without approval.
9. **[T1+] Check responsive and state edges.** At least one narrow (mobile) and one wide viewport; reload mid-flow; back/forward navigation; double-submit; session expiry if relevant. State that only works on first load is a finding.
10. **[All tiers] Evidence directory.** Store artifacts under a timestamped, task-named directory, e.g. `qa-evidence/<YYYYMMDD-HHMM>-<slug>/` containing screenshots (`01-before.png`, `02-after.png`, …), `console.log`, `network-summary.md`, and `checks.md` listing each check with pass/fail. Reference paths in the final report; do not dump raw artifacts into chat.

## Role split

QA finds and evidences; Implementer fixes. If one agent holds both roles
sequentially, say so and re-verify after fixes as QA, not as the fixer.
Fix caps below bound the Implementer batches between QA re-checks.

## Gates
- No "UI verified" claim without browser observation + at least screenshot and console evidence.
- Blockers/majors open = not deliverable, unless the user explicitly accepts them.
- Any action in a real signed-in session without prior approval fails the gate regardless of outcome.
- Zero checks executed = failed QA, reported as such.

## Rationalizations to reject
| Rationalization | Why it fails |
|---|---|
| "The code obviously renders X" | Rendering is empirical; CSS, state, and data conspire against obviousness. |
| "It worked on my first click-through" | One happy path, one viewport, warm cache — that is a sample of one. |
| "Console errors are pre-existing, ignore" | Prove they are pre-existing (check before your change) or own them. |
| "Screenshot looks fine" | Screenshots do not show focus order, network failures, or broken submit. |
| "Just test it in the user's logged-in tab" | Acting in a real account without consent risks real data and real side effects. |
| "Keep fixing, almost there" | Past the cap you are redesigning by increments; stop and re-plan with the user. |

## Evidence to report
Environment (URL, browser, viewports, account type); checks run with pass/fail per acceptance criterion; evidence directory path; findings by severity with fix status; regression tests added (command + observed output); what was NOT verified (browsers, devices, flows, production).

## Sources
Mechanisms adapted in original wording from: gstack (severity-tiered QA, regression-test-before-repair, fix caps, timestamped evidence, look-vs-act consent), agent-skills (browser testing and accessibility checks), everything-claude-code (browser-qa workflow), superpowers (verification-before-completion).

Evidence hygiene: screenshots/console/network captures can contain
tokens and PII. Redact before storing, keep evidence out of git
(gitignore it), and delete captures when the task closes.
