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
2. **Instrument** — Propose logging, metrics, and traces to the application (see examples below)
3. **Collect** — Review or propose aggregation and storage (Prometheus scrape, log shipper, OTLP endpoint); verify data arrives before proceeding
4. **Visualize** — Build dashboards using RED (Rate/Errors/Duration) or USE (Utilization/Saturation/Errors) methods
5. **Alert** — Define threshold and anomaly alerts on critical paths; test healthy, failed, low-traffic, and missing-series fixtures; verify notification routing with the operator before claiming coverage

## SRE-specific checks

- Query actual series names and labels before writing PromQL. The examples assume an authorized single service scrape scope and normalized route; add service grouping for multi-service queries.
- Separate scrape health from application availability. A disappearing series is not a zero.
- Distinguish alert evaluation, firing and receipt; all three require evidence.
- Threshold examples are illustrations, not universal defaults. Establish baseline, user impact and ownership first.
- Record expected metric, query, units, labels, no-data behavior, evaluation window, severity, and runbook.

## Quick-Start Examples

### Structured Logging (Node.js / Pino)
```js
import pino from 'pino';

const logger = pino({ level: 'info' });

// Good — structured fields, includes correlation ID
logger.info({ requestId: req.id, durationMs: elapsed }, 'order.created');

// Bad — string interpolation, no correlation
console.log('Order created');
```

### Prometheus Metrics (Node.js)
```js
import { Counter, Histogram, register } from 'prom-client';

const httpRequests = new Counter({
  name: 'http_requests_total',
  help: 'Total HTTP requests',
  labelNames: ['method', 'route', 'status'],
});

const httpDuration = new Histogram({
  name: 'http_request_duration_seconds',
  help: 'HTTP request latency',
  labelNames: ['method', 'route'],
  buckets: [0.05, 0.1, 0.3, 0.5, 1, 2, 5],
});

// Instrument a route
app.use((req, res, next) => {
  const end = httpDuration.startTimer({ method: req.method, route: req.route?.path ?? "unmatched" });
  res.on('finish', () => {
    httpRequests.inc({ method: req.method, route: req.route?.path ?? "unmatched", status: res.statusCode });
    end();
  });
  next();
});

// Expose scrape endpoint
app.get('/metrics', async (req, res) => {
  res.set('Content-Type', register.contentType);
  res.end(await register.metrics());
});
```

### OpenTelemetry Tracing (Node.js)
```js
import { NodeSDK } from '@opentelemetry/sdk-node';
import { OTLPTraceExporter } from '@opentelemetry/exporter-trace-otlp-http';
import { trace, SpanStatusCode } from '@opentelemetry/api';

const sdk = new NodeSDK({
  traceExporter: new OTLPTraceExporter({ url: 'http://jaeger:4318/v1/traces' }),
});
sdk.start();

// Manual span around a critical operation
const tracer = trace.getTracer('order-service');
async function processOrder(orderId) {
  const span = tracer.startSpan('order.process');
  span.setAttribute('operation.type', 'order-save');
  try {
    const result = await db.saveOrder(orderId);
    span.setStatus({ code: SpanStatusCode.OK });
    return result;
  } catch (err) {
    span.recordException(err);
    span.setStatus({ code: SpanStatusCode.ERROR });
    throw err;
  } finally {
    span.end();
  }
}
```

### Prometheus Alerting Rule
```yaml
groups:
  - name: api.rules
    rules:
      - alert: HighErrorRate
        expr: |
          sum by (route) (rate(http_requests_total{status=~"5.."}[5m]))
          / sum by (route) (rate(http_requests_total[5m])) > 0.05
          and on (route) sum by (route) (rate(http_requests_total[5m])) > 0.1
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Error rate above 5% on {{ $labels.route }}"
```

## Reference Guide

Load detailed guidance based on context:

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Logging | `references/structured-logging.md` | Pino, JSON logging |
| Metrics | `references/prometheus-metrics.md` | Counter, Histogram, Gauge |
| Tracing | `references/opentelemetry.md` | OpenTelemetry, spans |
| Alerting | `references/alerting-rules.md` | Prometheus alerts |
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
