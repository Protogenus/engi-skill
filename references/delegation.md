# Delegation

## Purpose

Use extra agents only where parallelism or independence buys measurable quality. Delegation is a tool with overhead — briefing, integration, conflict risk — not a sign of thoroughness.

## When to load

Load for T1/T2 work where subtasks might run in parallel, any independent review, or any handoff between agents or sessions. Skip for T0 and for single-threaded T1 work one agent can finish directly.

## Procedure

### 1. Decide whether to delegate at all

Delegate when at least one holds:

- **Independent questions:** research, codebase exploration, or audits whose answers don't depend on each other.
- **Disjoint write surfaces:** subtasks touch non-overlapping files, with no shared generated files, lockfiles, or schema.
- **Independence is the point:** review, security check, or refutation of a finding. The verifier must not be the implementer (T1+).
- **Context isolation helps:** a fresh agent judging an artifact without the implementer's assumptions.

Do not delegate:

- Tightly coupled implementation where each step informs the next; the coordinator ends up re-deciding everything anyway.
- Work smaller than its brief. If writing the brief takes longer than doing the task, do the task.
- Destructive, migration, or release steps. Keep those in the user-facing session where approval lives.
- To create the appearance of a team. Named roles without distinct inputs are overhead.

Single-agent fallback: run the same steps sequentially, changing role explicitly between implementation and review, and re-reading the diff cold. State in the report that verification was not independent.

### 2. Write a bounded brief

Every delegated task gets a written brief containing: objective in one sentence; acceptance criteria; files/areas owned and files explicitly off-limits; relevant context and decisions already made (so the agent doesn't relitigate them); constraints (no new dependencies, no commits, read-only, etc.); the exact evidence to return; and a stop condition — when to halt and report instead of improvising. Briefs live in files, not only in a prompt, so they survive context compaction and can be re-read by the reviewer.

### 3. Prevent conflicts before they happen

- Assign file ownership per agent; shared files get a single owner or are edited by the coordinator after integration.
- For parallel writers, isolate with separate worktrees or branches. Never run two writers in one working tree.
- Freeze interfaces first: if subtasks must agree on an API, schema, or format, the coordinator specifies it in every brief before dispatch.
- Cap concurrency to what the coordinator can actually review. Unreviewed parallel output is debt, not progress.

### 4. Require a structured handoff

No handoff, no acceptance. Each agent returns:

- **Task:** what was asked, and what was actually done (note any deviation).
- **Files touched:** complete list, including files read but not changed if that matters.
- **Evidence:** exact commands run with observed output (test results, counts, exit codes). "Tests pass" without the command and output is not evidence.
- **Open risks:** unverified items, assumptions, known gaps. An empty list must be explicit, not omitted.
- **Blockers/decisions needed:** anything requiring coordinator or user input.

Checked-nothing is failure: a review or audit that examined zero items reports failure, not a clean result.

### 5. Keep a ledger

The coordinator maintains a short ledger file: task list, owner, status, brief path, handoff path, verdict. Update it at each state change, not at the end. The ledger is the recovery point after compaction or session loss; anything only in conversation context is assumed lost.

### 6. Integrate and inspect

The coordinator reads every diff personally before merging — delegated output is untrusted until inspected. Check: scope creep beyond the brief, files outside ownership, weakened tests or thresholds, and whether claimed evidence reproduces. Re-run the key verification command after integration, on the integrated tree, not the agent's branch. Conflicts are resolved by the coordinator against the acceptance criteria, not by majority vote of agents; if two agents disagree on a factual question, settle it with a test or measurement, not rhetoric.

### 7. Cap fix loops

Review findings go back to the implementer with the specific failure. Cap the loop: after 3 failed fix rounds on the same issue (T2: 5), stop and escalate to the user with the history. Repeated failure usually means the brief, the approach, or the criteria are wrong — more rounds won't fix that.

## Gates

- No parallel writers without disjoint ownership or worktree/branch isolation.
- No acceptance without a structured handoff containing commands and observed output.
- T1+: final verifier differs from implementer, or the report states plainly that it didn't.
- Fix loop exceeding its cap stops and escalates; it does not silently continue.

## Rationalizations to reject

| Rationalization | Why it fails |
|---|---|
| "More agents means more thorough" | Unreviewed output and merge conflicts can make quality worse |
| "The agent said tests pass" | A claim is not evidence; require command + output, then re-run |
| "They'll sort out overlapping files" | Shared write surfaces are the top cause of lost work |
| "One more fix round will get it" | Past the cap, the approach is wrong, not the effort |
| "Reviewer agreed with implementer, so it's right" | Agreement without independent checking proves nothing |

## Evidence to report

Tasks delegated and why; brief and handoff locations; files each agent touched; verification commands re-run by the coordinator with results; conflicts found and how resolved; anything delegated but not independently verified.

## Loops and goal conditions (v0.2)

Before building any autonomous loop, all four must hold or don't build it:
a machine-decidable goal, boundary conditions that block gaming the metric
(anti-Goodhart), a stop bound (iterations/cost/time), and a named human who
owns judgment calls the loop cannot make. Write goals as end-states with
AND-joined criteria and a stated check whose output will be shown; then
reread the brief as a lazy agent hunting the cheapest easy-out
(delete-instead-of-fix, subset pass, gate gaming, claim-without-running) and
close those exits explicitly. Reject briefs missing scope, acceptance
criteria, or exclusions — fail closed, don't guess. Verifier failures are
data, not passes: distinguish quota/auth/rate-limit/timeout/model-error,
retry only the retryable, and never let one checked branch certify the rest.

## Sources

Mechanisms informed by obra/superpowers, addyosmani/agent-skills, affaan-m/everything-claude-code, garrytan/gstack, and trailofbits/skills (reference only; original wording).
