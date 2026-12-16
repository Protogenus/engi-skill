# Git and Release

## Purpose

Protect the user's existing work, keep history reviewable, and ship only what was actually verified — the exact commit that was tested, not a nearby one.

## When to load

Load before any commit, branch, merge, push, pull request, or release action, and whenever the working tree contains changes you did not make. T0 read-only work needs only §1.

## Procedure

### 1. Inspect before touching

Start every session that may modify code with `git status` and, if anything is modified, `git diff --stat`. Classify what you find: your changes, the user's uncommitted work, generated files, untracked files. Uncommitted user changes are presumed intentional and load-bearing. Work around them; if your task overlaps them, say so before editing, not after.

### 2. Protect uncommitted work

Never run reset, clean, stash, checkout-overwrite, rebase, or force-push over work you did not create without explicit user approval naming that action. "Tidy the tree" is not approval to discard. If a clean tree is genuinely required (release build, bisect), propose the least destructive option first: commit to a scratch branch, copy the files aside, or use a separate worktree — and let the user choose. Before any approved destructive step, record what exists (`git status`, diff saved to a file) so recovery is possible, and report where that record is.

### 3. Branch and worktree hygiene

- One branch per unit of work; name it for the change, not the agent.
- Use worktrees for parallel writers or for testing a different commit without disturbing the user's tree. Remove worktrees you created when done, after confirming nothing uncommitted lives in them.
- Do not commit directly to a protected or shared branch unless the project's own instructions say so.
- Rebase vs merge follows project convention; if unknown, merge — it never rewrites anyone else's history.

### 4. Commit discipline

- Small, coherent commits: one logical change each, tests included with the code they cover.
- Stage deliberately. Review the staged diff before committing; never blanket-stage a tree containing user changes, secrets, or generated noise.
- Messages state what changed and why, in the project's existing style. No claims in messages that the diff doesn't support.
- Never commit secrets, credentials, or local config. If one slips in, stop and tell the user — history rewriting is their call.
- Commit only when asked or when the workflow explicitly calls for it (e.g. per-task commits in an approved plan). Otherwise leave work uncommitted and say so.

### 5. Review the final diff

Before delivery, read the full diff yourself, start to finish. Check for: scope creep, debug leftovers, weakened tests or thresholds, unrelated formatting churn, and files that shouldn't ship. Report the diff stat. A diff you haven't read is not ready, however green the tests are.

### 6. Pull requests from evidence

PR descriptions are assembled from what actually happened: summary of the change, acceptance criteria and how each was verified, exact test commands with results, known limitations and unverified items, and risk/rollback notes for T2. Do not paste aspirational text. If a check was skipped, the PR says so.

### 7. Release checklist (T2)

- Version bumped per the project's scheme; changelog updated from the actual merged changes.
- Verification run on the exact commit being released (exact-head rule): check out that commit, run the suite, record command and output. Testing a branch and shipping a different tree invalidates the evidence.
- Build artifacts produced from that commit, with checksums where the project uses them.
- Rollback plan written before release: previous version identified, revert path tested or explicitly untested, data/migration reversibility stated.
- Approval obtained for publishing, tagging, or deploying — these are external and often irreversible.
- After release, verify the shipped artifact exists and starts; report what was observed, not what was intended.

### 8. Finishing a branch

Present options, don't pick silently: merge, open a PR, keep the branch for later, or discard. Discarding requires explicit approval and a check for uncommitted or unmerged work first. Whichever is chosen, state the resulting state of the tree and branch so the user can verify.

## Gates

- No destructive git operation over others' work without explicit, specific approval.
- No commit containing unreviewed staged changes or secrets.
- No release without exact-head verification and a rollback plan.
- No push, publish, or deploy without approval (external, costly, or irreversible).

## Rationalizations to reject

| Rationalization | Why it fails |
|---|---|
| "Stashing their changes is harmless" | Stashes get forgotten, conflict, or vanish; it's still moving user work |
| "Tests passed on my branch, ship the merge" | The merged tree is a different tree; verify the exact head |
| "Force-push, nobody else uses this branch" | You don't know that; rewriting shared history needs approval |
| "The diff is big but the tests are green" | Green tests don't review scope creep or weakened assertions |
| "Changelog can be written from memory" | Memory invents; write it from the merged commits |

## Evidence to report

Initial `git status` findings and how pre-existing changes were treated; commits created (hashes, subjects); diff stat of the delivered change; verification commands run on the exact shipped commit with output; release version, artifact, rollback path; anything left uncommitted, unpushed, or unverified.

## Approval binding and post-deploy (v0.2)

Bind approvals to the exact artifact: repo + PR + head SHA. If the head
moves, the approval is void; never replay an approval after an unknown
state (timeout, partial deploy) without re-checking. After deploy, verify
production against the pre-deploy baseline (health, error rate, key flow)
for a stated window — shipping is not done at merge. For issue/PR queues:
compute the full triage first, present every proposed write for approval,
and close nothing without evidence (merged PR/commit cited).

## Sources

Mechanisms informed by obra/superpowers, addyosmani/agent-skills, garrytan/gstack, affaan-m/everything-claude-code, and trailofbits/skills (reference only; original wording).
