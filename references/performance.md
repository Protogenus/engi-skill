# Performance and Measurement Honesty

Purpose: make performance claims that survive scrutiny; a single observed
run is an anecdote, not a measurement.
When to load: optimization work, benchmark claims, "it's faster now",
capacity or regression questions.

## Procedure

1. **Name the limiter first.** Profile before optimizing; state the
   bottleneck (CPU, IO, network, lock, allocation) with evidence. Optimizing
   a non-limiter is churn.
2. **Baseline before change**, same machine, same data, same build flags.
   Record environment with the number.
3. **Repeat and alternate.** At least 5 runs per side, alternating
   old/new to cancel drift (thermal, cache, background load). Report
   median and spread, not the best run.
4. **Delta inside the spread = no difference.** If run-to-run variance
   covers the claimed gain, say so. Cap claimed gain by arithmetic: a
   component that is 10% of runtime cannot yield a 50% total gain.
5. **Tune both sides fairly.** No comparing tuned-new against
   untuned-old, warm cache against cold, or different datasets.
6. **Correctness gate.** Performance change ships only with the same
   verification as any T1/T2 change; faster and wrong is wrong.

## Gates

- No baseline → no improvement claim, only a current-state measurement.
- Single run → label it anecdotal in the report.
- Benchmark harness changed mid-comparison → restart the comparison.

## Rationalizations to reject

| Excuse | Reality |
|---|---|
| "It felt faster" | Feelings don't survive code review; measure. |
| "Best run improved 40%" | Best-of-N is selection bias; median + spread or it didn't happen. |
| "Micro-benchmark proves production gain" | Micro ≠ workload; validate on representative data. |

## Evidence to report

Baseline and post-change medians with spread, run count, environment,
limiter identified, correctness checks run, and what was not measured.

Sources: mechanisms adapted from gstack (benchmark vet-the-number),
everything-claude-code (benchmark-optimization-loop frozen evaluator),
Addy Osmani agent-skills (performance-optimization).
