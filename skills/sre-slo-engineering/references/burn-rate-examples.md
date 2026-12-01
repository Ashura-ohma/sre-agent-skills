### Prometheus SLO Alerting Rule (Multiwindow Burn Rate)

For a 99.9% request-based SLO, 30-day window and roughly uniform traffic, example budget consumption and thresholds:

| Long | Short | Burn rate | Error ratio | Action |
|---|---|---|---|---|
| 1h | 5m | 14.4 | 0.0144 | Page |
| 6h | 30m | 6 | 0.006 | Page |
| 3d | 6h | 1 | 0.001 | Ticket |

Derive thresholds from fraction × SLO window / alert window. Apply both long and short thresholds to the same service identity. With fluctuating traffic, estimate exact budget consumption from eligible request counts rather than assuming uniform load. Treat absence separately; derive an appropriate low-volume policy.

```yaml
groups:
  - name: slo_availability
    rules:
      - alert: FastErrorBudgetBurn
        expr: |
          (
            sum by (service) (rate(http_requests_total{status=~"5.."}[1h]))
            / sum by (service) (rate(http_requests_total[1h]))
          ) > 0.0144
          and on (service)
          (
            sum by (service) (rate(http_requests_total{status=~"5.."}[5m]))
            / sum by (service) (rate(http_requests_total[5m]))
          ) > 0.0144
        labels:
          severity: critical
        annotations:
          summary: "Sustained SLO budget burn on {{ $labels.service }}"
      - alert: MediumErrorBudgetBurn
        expr: |
          (
            sum by (service) (rate(http_requests_total{status=~"5.."}[6h]))
            / sum by (service) (rate(http_requests_total[6h]))
          ) > 0.006
          and on (service)
          (
            sum by (service) (rate(http_requests_total{status=~"5.."}[30m]))
            / sum by (service) (rate(http_requests_total[30m]))
          ) > 0.006
        labels:
          severity: critical
        annotations:
          summary: "Sustained SLO budget burn on {{ $labels.service }}"
      - alert: SlowErrorBudgetBurn
        expr: |
          (
            sum by (service) (rate(http_requests_total{status=~"5.."}[3d]))
            / sum by (service) (rate(http_requests_total[3d]))
          ) > 0.001
          and on (service)
          (
            sum by (service) (rate(http_requests_total{status=~"5.."}[6h]))
            / sum by (service) (rate(http_requests_total[6h]))
          ) > 0.001
        labels:
          severity: warning
        annotations:
          summary: "Sustained SLO budget burn on {{ $labels.service }}"
```

Illustrative starting thresholds from [Google SRE Workbook](https://sre.google/workbook/alerting-on-slos/). Configure notification grouping/inhibition for the same service; do not infer that an absent alert means the service is healthy. Confirm label cardinality and notification routing before use. Do not apply these examples to production automatically.

### PromQL Golden Signal Queries

```promql
# Latency — 99th percentile request duration
histogram_quantile(0.99, sum(rate(http_request_duration_seconds_bucket[5m])) by (le, service))

# Traffic — requests per second by service
sum(rate(http_requests_total[5m])) by (service)

# Errors — error rate ratio
sum(rate(http_requests_total{status=~"5.."}[5m])) by (service)
  /
sum(rate(http_requests_total[5m])) by (service)

# Saturation — CPU throttling ratio
sum(rate(container_cpu_cfs_throttled_seconds_total[5m])) by (pod)
  /
sum(rate(container_cpu_cfs_periods_total[5m])) by (pod)
```

