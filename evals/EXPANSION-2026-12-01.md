# Domain expansion review (v0.3.0)

The next seven requested upstream skills were imported selectively as five distinct entry points to avoid overlapping triggers:

| Upstream | Adaptation |
|---|---|
| Jeffallan devops-engineer | sre-devops-pipelines, GitLab and Docker references |
| Jeffallan postgres-pro and database-optimizer | sre-database-performance, one shared entry point with both references |
| Jeffallan cloud-architect | sre-cloud-architecture, provider-neutral architecture and migration review |
| Jeffallan spec-miner | sre-service-discovery, authorized local source documentation |
| Superpowers writing-plans and Matt Pocock grill-with-docs (grilling and domain-modeling) | sre-implementation-planning, evidence-based clarification, review and handoff |

Exact source paths, revisions and original hashes are recorded in UPSTREAM.json. Preserve MIT notices; original upstream files remain accessible via the pinned source links.

## Findings and verification

- Original DISTINCT-to-EXISTS example changed output multiplicity when email values were repeated or NULL. A falsifying regression actually failed against the pinned upstream source; preserving DISTINCT passes the same fixture.
- The correlated aggregate and positive IN-to-EXISTS samples were executed against synthetic SQLite data; matching result multisets, not a claim of PostgreSQL performance or SQL engine equivalence in all contexts.
- GitLab DAG can skip stage barriers: a required lint job cannot be left out of build dependencies. Added a fictional YAML fixture, checked dependency graph locally; not an actual GitLab pipeline run.
- Original Node Docker sample omitted dev dependencies before compilation; changed order to install, build, prune. Test checks the sequence; no actual Docker image build on this executor.
- Removed assumptions that sequential scans are inherently bad, EXPLAIN ANALYZE is non-executing, concurrent indexes have no locks, all services need multi-region HA, or all plans must use a named subagent framework. Production-specific decisions require their own scope and evidence.
- Existing 11 local tests plus six new tests: 17/17 pass. Existing promtool fixture workflow remains enabled. 17 quality scenarios and 13 routing cases are specified; independent model trials still not scored.

Stop after this review pass: the next high-value evidence is real agent behavior, GitLab lint against a concrete authorized project, and PostgreSQL/Docker validation for a declared version and workload. Do not add redundant skills just to increase count.
