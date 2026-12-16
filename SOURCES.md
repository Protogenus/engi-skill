# Sources, Attribution, and Licenses

This package is an original synthesis. No source text or code was copied;
mechanisms and ideas were studied in the repositories below and
reimplemented in original wording. Design decisions are traced in
`docs/traceability.md`.

| Source | Audited commit | License | How used |
|---|---|---|---|
| garrytan/gstack | f584113a26e7 | MIT (+ third-party notices in its NOTICE.md) | Reference: scale gates, guard hooks, QA evidence, ship flow |
| obra/superpowers | 522986dabe61 | MIT | Reference: brainstorming/spec/plan pipeline, TDD & debugging discipline, verification gate, SDD ledger |
| affaan-m/everything-claude-code | bf100d562a66 | MIT (+ nested third-party licenses) | Reference: fact-forcing hooks, continuous learning, installer/consent patterns |
| addyosmani/agent-skills | 57d90c8b288b | MIT | Reference: skill anatomy, constraint contracts, eval tiers, anti-multi-agent orchestration |
| trailofbits/skills | c8b882174a4a | **CC BY-SA 4.0** | **Reference only.** No text, tables, schemas, or scripts adapted, because CC BY-SA share-alike would impose its terms on adapted material. Mechanisms (refutation review, coverage-bounded reporting, variant analysis) were reimplemented from scratch in original words. |

This package itself is MIT-licensed (see `LICENSE`). If you later adapt
material directly from a CC BY-SA source, isolate it in a clearly marked
subtree under CC BY-SA 4.0 with attribution, or obtain permission — do not
mix it silently into MIT-licensed files. Likewise, gstack and
everything-claude-code contain third-party material under their own notices;
vendoring their files requires carrying those notices too.
