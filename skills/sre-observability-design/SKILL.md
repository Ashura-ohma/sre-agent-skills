---
name: sre-observability-design
description: "Design or review Prometheus metrics, Grafana dashboards, SLOs, alerts, and telemetry coverage for service reliability."
license: MIT
---


# Observability design
Start from the service owner, user-visible failure, expected baseline and operational response. Inventory existing signals before proposing a new metric or alert.
- Select availability, latency, throughput and saturation signals; separate application symptoms from infrastructure causes.
- Define metric units, labels and aggregation explicitly. Avoid unbounded user IDs, full URLs, and sensitive labels.
- For counters, compute rates over a window appropriate to scrape interval; distinguish zero from absent telemetry. Validate numerator and denominator dimensions and traffic floors for ratios.
- Alerts require a meaningful symptom, evaluation duration, severity, owner, runbook, and an explicit missing-data decision. Use deduplication and inhibition where appropriate.
- Validate expressions on representative historical good and bad periods, including no traffic and missing series. Prefer staged review or synthetic data before enabling notifications.
- Link dashboards to relevant runbooks and show the same scope/units as the alert. Avoid claiming coverage until data and notification path are verified.
Deliver: coverage gaps, proposed definitions, expected behavior, noise tradeoffs, and validation evidence.
