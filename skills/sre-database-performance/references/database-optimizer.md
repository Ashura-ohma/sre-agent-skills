# Cross-database optimization patterns

Operate only on authorized repositories and synthetic or approved read-only environments. Use reviewable proposals for live changes; no credentials, sensitive data, intrusive tests or autonomous production operations. Verify claims using scoped evidence.

## Core Workflow

1. **Analyze Performance** — Capture baseline metrics and read plain EXPLAIN first; run executing plans only on approved bounded reads or synthetic data
2. **Identify Bottlenecks** — Find inefficient queries, missing indexes, config issues
3. **Design Solutions** — Create index strategies, query rewrites, schema improvements
4. **Implement Changes** — Propose isolated measured changes; do not apply to live systems
5. **Validate Results** — Re-run the same safe test, compare costs, measure wall-clock improvement, document changes

> ⚠️ Always test changes in non-production first. Recommend an abort and operator-approved rollback if regressions are observed.

### Reading EXPLAIN Output — Key Patterns to Find

| Pattern | Symptom | Typical Remedy |
|---------|---------|----------------|
| `Seq Scan` on large table | High row estimate, no filter selectivity | Evaluate selectivity, distribution and index cost; broad sequential scans can be optimal |
| `Nested Loop` with large outer set | Repeated work proportional to outer rows and inner work | Consider Hash Join; index inner join key |
| `cost=... rows=1` but actual rows=50000 | Stale statistics | Run `ANALYZE <table>;` |
| `Buffers: hit=10 read=90000` | Low buffer cache hit rate | Increase `shared_buffers`; add covering index |
| `Sort Method: external merge` | Sort spilling to disk | Increase `work_mem` for the session |

