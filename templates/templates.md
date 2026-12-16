# Templates

Copy the block you need; delete the rest. Keep them short — a template that
takes longer to fill than the task is a bug.

## Plan (T1 brief / T2 full)

```
Objective: <one sentence, user's terms>
Acceptance criteria: <testable list>
Tier: T1 | T2   Risks: <top 3>
Tasks:
 1. <slice> — files: <paths> — interface: <signature/contract>
    verify: <command + expected observation>
Alternatives considered: <option, why rejected>   (T2)
Rollback: <how to undo>                            (T2)
Approval: <who/when, T2 only>
```

## Delegation brief

```
Task: <bounded outcome>
Owns (may edit): <paths>   Must not touch: <paths>
Context: <acceptance criteria, interfaces, relevant decisions>
Done when: <verifiable condition>   Stop/escalate when: <bound: rounds, cost, blocker>
Report back: files changed, commands run + output, open risks
```

## Handoff (agent → agent / session → session)

```
State: <what is done, with evidence>
In progress: <task, exact stopping point>
Next: <ordered next steps>
Decisions: <decision + why + who approved>
Risks/blockers: <list>
Uncommitted work: <paths, whose, do-not-touch notes>
```

## Delivery report

```
Changed: <files + one-line why each>
Verified: <command> → <observed result>
Not verified: <explicit list>
Risks/open: <known issues, follow-ups>
```

## Ledger (delegation / long tasks)

```
# | Task | Owner | State | Evidence | Next
```

## Checkpoint (20-30 lines max)

```
Goal / Tier / Done (evidence) / In progress / Decisions / Next / Risks
```

## ADR-lite (canonical fields)

```
Context / Decision / Alternatives rejected / Consequences / Reversal cost
```

## Threat model (lite)

```
Assets / Actors / Entry points / Trust boundaries / Top threats / Mitigations / Residual
```

## Review verdict

```
Spec compliance: PASS|FAIL (evidence)   Code quality: PASS|FAIL (evidence)
Blocking findings: file:line + failure scenario   Non-blocking: list
```

Briefs must include constraints, exclusions, stop condition, and exact
evidence required (see delegation.md); handoffs must include per-file
committed/uncommitted status. One shape per artifact — modules reference
this file rather than redefining fields.
