# Design and attribution

This edition starts from actual MIT-licensed upstream source rather than writing thin replacements. Exact commit IDs, paths and original SHA-256 digests are in [UPSTREAM.json](UPSTREAM.json). Full upstream notices are preserved in LICENSE files.

- Matt Pocock: writing-for-agents, skill mechanics, handoff; adapted for SRE knowledge and incident continuity.
- Superpowers: verification-before-completion and selected systematic-debugging phases; adapted for evidence-limited live systems.
- Jeffallan: monitoring-expert, sre-engineer and kubernetes-specialist, selected relevant reference documents; adapted to evidence-first operational review.

Changes: removed example load tests and automatic restarts; fixed high-cardinality path fallback, mismatched PromQL labels and medium burn-rate threshold; distinguished time-based and request-based budgets, scrape health and actual service health; made mutation a separately approved operator action. Not all upstream reference materials are included; reviewed selection avoids unrelated domains and overlapping guidance. Retained original attribution; no affiliation or endorsement is claimed.

Next: real baseline vs adapted behavior evaluation using synthetic cases, not a claim of superiority.

See the [regression review](evals/REVIEW-2026-12-01.md) for v0.2.1 fixes and limitations.

The 0.3.0 domain expansion combines overlapping PostgreSQL and general database optimization into one entrypoint; combines writing-plans and grill-with-docs into planning. See [expansion review](evals/EXPANSION-2026-12-01.md).
