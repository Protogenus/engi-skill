# Known Limitations and Future Work

Honest scope for v0.2.0. v0.1 was a 10-minute sprint build; v0.2 adds
deep-audit addenda, live scenario runs, and a comparative benchmark
(`docs/benchmark-report.md`).

## Limitations

- **Not battle-tested.** Live-tested on eight fixture scenarios and a
  14-run benchmark, not weeks of real projects. Expect friction.
- **Benchmark ceiling effect.** Comparative runs (7 conditions × 2 tasks)
  all passed hidden tests including baseline; tasks were too easy to
  discriminate. See benchmark report for what would.
- **Instructions, not enforcement.** Nothing here blocks a destructive
  command or compels compliance. Runtime permissions, sandboxing, CI gates,
  and branch protection must carry the guarantees (see
  `references/safety.md`).
- **Audit depth:** superpowers + agent-skills read in full; ECC 83/328
  canonical read in full, rest triaged; gstack 48/76 read in full; Trail of
  Bits ~22/98 read in full, rest skimmed/dismissed by category. Niche
  non-engineering capabilities deliberately excluded.
- **No bundled browser.** Hooks (destructive guard, secret scanner),
  installer, validator, preflight, and routing eval ship in `scripts/`
  and `evals/`. Browser QA still needs your harness's browser tooling.
- **Single-package routing.** One skill with on-demand references trades
  fine-grained auto-triggering (many small skills) for low always-on context
  cost. Harnesses that only match on description may under-trigger for
  narrow tasks like pure security review.

## Future work (in value order)

1. Behavioral evals: routing prompts (positive/negative) + pressure
   scenarios, regraded per release — the strongest idea in agent-skills.
2. Production-scale comparative benchmark (days-long tasks).
3. Behavioral routing evals with a real model in the loop (current eval
   is deterministic vocabulary coverage only).
4. Split security/browser modules into separately triggerable skills if
   routing evals show under-triggering.
5. Learnings store with pruning/provenance, if a memory backend is present.
