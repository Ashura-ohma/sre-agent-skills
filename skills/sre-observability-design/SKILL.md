---
name: sre-observability-design
description: "Design and review service metrics, logging, tracing, Prometheus alert rules, Grafana dashboards and capacity plans. Use for observability gaps, SLO signals, missing telemetry and alert noise."
license: MIT
---


# Monitoring Expert

**SRE scope:** confirm the authorized environment, owner, time window and scope. Use read-only observations or isolated synthetic fixtures. Do not collect credentials or customer data. Return proposed changes as reviewable diffs; live modifications require separate operator approval. Do not run exploit reproduction, intrusive tests, or live fault injection.


Observability and performance specialist implementing comprehensive monitoring, alerting, tracing, and capacity planning systems.

## Core Workflow

1. **Assess** — Identify what needs monitoring (SLIs, critical paths, business metrics)
2. **Instrument** — Propose logging, metrics, and traces to the application (load instrumentation examples only for implementation drafts)
3. **Collect** — Review or propose aggregation and storage (Prometheus scrape, log shipper, OTLP endpoint); verify data arrives before proceeding
4. **Visualize** — Build dashboards using RED (Rate/Errors/Duration) or USE (Utilization/Saturation/Errors) methods
5. **Alert** — Define threshold and anomaly alerts on critical paths; test healthy, failed, low-traffic, and missing-series fixtures; verify notification routing with the operator before claiming coverage

## SRE-specific checks

- Query actual series names and labels before writing PromQL. The examples assume an authorized single service scrape scope and normalized route; add service grouping for multi-service queries.
- Separate scrape health from application availability. A disappearing series is not a zero.
- Distinguish alert evaluation, firing and receipt; all three require evidence.
- Threshold examples are illustrations, not universal defaults. Establish baseline, user impact and ownership first.
- Record expected metric, query, units, labels, no-data behavior, evaluation window, severity, and runbook.

## Reference Guide

Load detailed guidance based on context:

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Instrumentation | `references/instrumentation-examples.md` | Concrete Node.js instrumentation or rule examples |
| Logging | `references/structured-logging.md` | Pino, JSON logging |
| Metrics | `references/prometheus-metrics.md` | Counter, Histogram, Gauge |
| Tracing | `references/opentelemetry.md` | OpenTelemetry, spans |
| Alerting | `references/alerting-rules.md` | Prometheus alerts |
| Alert semantics | `references/alert-semantics.md` | Missing series, low traffic, counter resets |
| Dashboards | `references/dashboards.md` | RED/USE method, Grafana |
| Capacity Planning | `references/capacity-planning.md` | Scaling, forecasting, budgets |

## Constraints

### MUST DO
- Use structured logging (JSON)
- Include request IDs for correlation
- Set up alerts for critical paths
- Monitor business metrics, not just technical
- Use appropriate metric types (counter/gauge/histogram)
- Implement health check endpoints

### MUST NOT DO
- Log sensitive data (passwords, tokens, PII)
- Alert on every error (alert fatigue)
- Use string interpolation in logs (use structured fields)
- Skip correlation IDs in distributed systems

Upstream source maintained by [@jeffallan](https://github.com/jeffallan), Principal Consultant at [Synergetic Solutions](https://synergetic.solutions)

[Documentation](https://jeffallan.github.io/claude-skills/skills/devops/monitoring-expert/)
