# Alert semantics and synthetic regression cases

Use this for missing series, low traffic, and counter reset handling. Example service labels are fictional.

## Ratio alert

For a service with a 5% 5xx threshold and an illustrative minimum of 30 requests in 5 minutes:

```promql
(
  sum by (service) (increase(http_requests_total{status=~"5.."}[5m]))
  /
  sum by (service) (increase(http_requests_total[5m]))
) > 0.05
and on (service)
sum by (service) (increase(http_requests_total[5m])) >= 30
```

Use a longer window or a separately justified absolute error-count signal for low-volume critical services. If the error series is absent but the denominator is valid, treat zero only when instrumentation guarantees that absent error labels mean no errors. Do not use a global vector(0) to fill arbitrary service labels.

## Missing telemetry

`up == 0` means an existing scrape failed, not a vanished target. For a known static service, use a bounded scoped identity such as `absent_over_time(up{job="checkout"}[5m])`. If all expected jobs are supplied independently, compare that inventory against recently observed targets; the inventory must not be derived from the same disappearing exporter. Check absence at target granularity where redundancy matters. Treat monitoring-path failures separately from customer availability.

## Expected results

| Fixture | Expected |
|---|---|
| 100 eligible requests; 10 errors | Ratio condition true |
| 2 eligible requests; 1 error | Ratio alert suppressed by traffic floor; consider separate low-volume signal |
| No requests; healthy scrape | Ratio undefined; not proof of healthy service |
| Scrape series missing | Missing telemetry signal; not automatically outage |
| Counter restart | increase handles resets; validate scrape gaps and aggregation |

Verify with actual promtool rules tests before deployment; these examples are not a live rule.

The [rule fixture](rule-tests/rules.yml) and [test data](rule-tests/tests.yml) implement this example in executable Prometheus form. From the containing directory, run `promtool check rules rules.yml` and `promtool test rules tests.yml`. The repository CI runs these against a pinned Prometheus version. The rules are intentionally static fictional examples, not a deployable policy for arbitrary environments.
