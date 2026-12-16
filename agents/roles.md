# Roles

## Purpose

Six logical responsibilities, not six permanent agents. Roles define who owns what, what each must not do, and what passes between them — so work can be split across agents when that helps, or sequenced within one agent when it doesn't.

## When to load

Load when assigning work across agents, when a single agent is sequencing a T1/T2 task through phases, or when deciding who verifies what. Skip for T0.

## The roles

| Role | Owns | Must not do | Inputs | Outputs |
|---|---|---|---|---|
| **Coordinator** | Objective, tier, task decomposition, briefs, ledger, integration, final report | Implement delegated tasks itself while coordinating; accept uninspected output | User request, repo state | Briefs, ledger, integrated result, evidence report |
| **Planner** | Requirements, alternatives, architecture, plan, acceptance criteria, risks | Write production code; approve its own plan for T2 | Objective, codebase exploration | Spec/plan with criteria, decision records |
| **Implementer** | Code and tests for its brief, within owned files | Expand scope; weaken tests/thresholds; certify its own work as verified | Brief, plan, owned file list | Diff, structured handoff with commands + output |
| **Reviewer** | Independent diff review: correctness, scope, quality, criteria coverage | Edit the code under review (report-only); rubber-stamp | Diff, brief, acceptance criteria | Findings by severity, verdict, what was checked |
| **Security reviewer** | Threat-relevant review: auth, input handling, secrets, dependencies, data exposure | Sign off areas it didn't examine; act as general reviewer by default | Diff, data-flow context | Findings, checked-scope statement, residual risks |
| **QA** | Behavioural verification: running the thing, browser/interface checks, regression tests | Fix product code while verifying (report, then hand back); claim coverage it didn't run | Acceptance criteria, running build | Evidence: commands, outputs, screenshots/observations, gaps |

## Rules

1. **Roles are hats, not headcount.** One agent may hold several roles sequentially. Announce role switches in the ledger or report so the reasoning stays auditable ("implementing" vs "now reviewing cold").
2. **Implementer ≠ final Reviewer on T1+.** Where a second agent exists, verification goes to it. Where none exists, the same agent reviews after a deliberate reset — re-read the brief and diff fresh, run the checks, and state in the report that verification was not independent. Never present self-review as independent review.
3. **Reviewers are report-only.** Reviewer, Security reviewer, and QA produce findings and evidence; fixes return to the Implementer. This keeps authorship clear and prevents reviewers from quietly becoming co-authors of what they then approve. (Exception: T0/T1 trivial fixes the user explicitly asks the reviewer to apply — then it stops being the reviewer for that change.)
4. **Depth limit.** Roles do not spawn further roles beyond one level without the Coordinator's explicit decision. A reviewer needing a specialist check asks the Coordinator, who briefs it. Unbounded fan-out produces unreviewable volume.
5. **Checked-nothing is failure.** A review, security pass, or QA run that examined zero items, ran zero commands, or couldn't access the artifact reports failure with the reason — never a clean verdict.
6. **Security reviewer is conditional, not ceremonial.** Engage it when the change touches authentication, authorization, input parsing, secrets, dependencies, network exposure, or sensitive data (most T2, some T1). Skip it for changes with no security surface, and say it was skipped and why.
7. **Coordinator owns conflicts.** Disagreements between roles are resolved against acceptance criteria and evidence — a failing test or measurement outranks an opinion. Unresolvable or consequential conflicts go to the user with both positions stated.
8. **Approval stays with the user.** No role may approve its own irreversible, external, or costly action. The Coordinator surfaces these; the user decides.

## Tier scaling

- **T0:** one agent, no role ceremony. Implement, sanity-check, report.
- **T1:** Coordinator + Implementer + Reviewer (may be one agent sequenced, with independence caveat; two agents preferred). Planner and QA fold into Coordinator/Reviewer unless the task needs them.
- **T2:** Planner before Implementer; Reviewer and QA both verify; Security reviewer if any security surface; user approval at plan and release gates.

## Rationalizations to reject

| Rationalization | Why it fails |
|---|---|
| "I reviewed my own code carefully, that's independent" | Same assumptions that wrote the bug will approve it |
| "The reviewer fixed it, so it's reviewed" | Fixing makes them an author; the fix itself is now unreviewed |
| "Every task needs all six roles" | Ceremony on small work burns context and teaches agents to skip it when it matters |
| "Security signed off" (nothing examined) | A verdict without a checked-scope statement is a false claim |
| "More sub-agents under each role = deeper" | Depth without coordination is unreviewable volume |

## Evidence to report

Which roles were used, by whom (separate agents or sequenced), independence of final verification, each verifier's checked scope and verdict, findings and their disposition, roles deliberately skipped and why.

## Sources

Mechanisms informed by addyosmani/agent-skills, obra/superpowers, trailofbits/skills, garrytan/gstack, and affaan-m/everything-claude-code (reference only; original wording).
