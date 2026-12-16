# Planning

Turn a request into a sized, testable plan before touching code — ceremony proportional to risk, never more.
Output is a decision record someone else (human or agent) could execute and verify without re-asking the same questions.

## When to load

Any T1/T2 work, ambiguous requests, or multi-file change. T0: skip; state intent in one line and proceed.

## Procedure

1. **Inspect before asking. [all tiers]** Read project instructions (`AGENTS.md`, `CLAUDE.md`, README, contributing docs), build/test commands, and the code the request touches. Check working-tree state; note uncommitted user changes and treat them as untouchable unless the task says otherwise. Most "ambiguity" is answerable from the repo — asking what the repo already answers wastes the user's attention.
2. **Restate the objective. [T1+]** One short paragraph: what changes, for whom, what stays the same, explicit non-goals. If you cannot write this, you do not understand the task yet; go back to step 1 or ask.
3. **Triage by knowledge state. [all tiers]** Clear task with obvious implementation → just do it. Small standalone change → proceed with stated defaults, flagged in the report. Missing information that changes what gets built → ask. Throwaway spike → label it throwaway, no plan/tests required, but keeping spike code re-enters this procedure at T1.
4. **Ask only consequential questions, batched. [T1+]** A question earns its place only if different answers produce materially different work (scope, data model, public API, destructive migration, cost). Batch them in one message, each with your recommended default so "yes" is a complete answer. Never drip-feed one question per turn; never ask about style the codebase already settles.
5. **Write acceptance criteria. [T1+]** Observable, checkable statements: inputs → expected behavior, edge cases, failure modes, performance/security constraints if relevant. Each criterion must name how it will be verified (test, command, manual check). "Works well" is not a criterion; "p95 < 200ms on fixture X, measured by Y" is.
6. **Compare alternatives. [T2, or T1 with real forks]** Two or three viable approaches, one line each on tradeoffs (complexity, reversibility, blast radius, dependency cost), plus your recommendation and why. Include "do nothing / smallest change" when it is honestly viable.
7. **Record consequential decisions ADR-lite. [T2]** Five lines per decision: context, decision, alternatives rejected, consequences, reversal cost. Store with the project (e.g. a decisions folder) if the repo has such a convention; otherwise in the plan. Decisions buried in chat history do not exist for the next agent.
8. **Decompose into tasks. [T1+]** Each task is the smallest unit with its own verification step and, where commits are wanted, its own commit. Per task specify: files touched, interfaces consumed/produced (exact signatures where cross-task), steps, and the verification command with expected result. Mark dependencies and which tasks are genuinely independent (parallel-safe: disjoint files, no shared state).
9. **List risks and review focus. [T2]** Name the handful of ways this change most plausibly breaks (data loss, auth bypass, silent behavior change, migration failure) and pin a check for each into the owning task — not into a vague final "test everything" step.
10. **Self-review the plan. [T1+]** Check: every acceptance criterion covered by a task; no task references undefined interfaces; names/types consistent across tasks; plan size proportional to the change (a plan much longer than the spec is a transcript, not a plan). For T2, get an independent read: subagent if available, else a fresh-context self-review pass against the criteria only.

## Gates

- **T2 approval gate:** no implementation until the user approves scope, approach, and any irreversible/external/costly step (migration, deletion, publish, spend). Approval of a plan is approval of its listed consequences — surface them explicitly before asking.
- **Uncommitted-work gate:** if the plan would overwrite, reformat, or entangle existing uncommitted changes, stop and ask or isolate (separate worktree/branch) first.
- **Unknown-repo gate:** if build/test commands cannot be discovered, say so in the plan; do not invent verification steps that cannot run.

## Rationalizations to reject

| Excuse | Reality |
|---|---|
| "It's obvious, planning is overhead." | Then the plan is three lines. Write them; obvious-to-you is not obvious to the verifier. |
| "I'll ask questions as they come up." | Drip-feed questions stall work and hide total scope. Batch consequential ones up front. |
| "The user said 'just build it'." | That waives ceremony, not acceptance criteria. State defaults and proceed. |
| "We can decide the data model during implementation." | Data model is the expensive-to-reverse part. That is exactly what planning is for. |
| "A bigger plan looks more thorough." | Unverifiable bulk hides gaps. Every line should change a decision or a check. |
| "Approval would slow us down." | T2 without approval converts a reversible discussion into an irreversible action. |

## Evidence to report

Tier and why; objective + non-goals; questions asked and defaults assumed; acceptance criteria with verification method each; alternatives considered (T2); plan location or inline task list; approval status; what remains unknown or unverified.

## Acceptance integrity (v0.2)

Distinguish criteria captured from the user vs. criteria you inferred;
inferred ones need acceptance before they gate work. List prohibited side
effects alongside acceptance criteria. After implementation, reconcile
planned impact vs. actual diff: files touched that weren't planned, or
planned files untouched, both need explanation. Reread acceptance criteria
as a lazy implementer and close easy-outs (see delegation.md).

Sources: mechanisms adapted in original wording from Superpowers (brainstorming triage, spec/plan formats), Addy Osmani agent-skills (spec/planning/ADR skills), GStack (scale gates, plan review). See SOURCES.md.
