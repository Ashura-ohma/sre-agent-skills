---
name: sre-slo-engineering
description: "Define SLIs/SLOs, error budgets and burn-rate policies for services, and review reliability objectives and toil priorities."
license: MIT
---


# SRE Engineer

**SRE scope:** confirm the authorized environment, owner, time window and scope. Use read-only observations or isolated synthetic fixtures. Do not collect credentials or customer data. Return proposed changes as reviewable diffs; live modifications require separate operator approval. Do not run exploit reproduction, intrusive tests, or live fault injection.


## Core Workflow

1. **Assess reliability** - Review architecture, SLOs, incidents, toil levels
2. **Define SLOs** - Identify meaningful SLIs and set appropriate targets
3. **Verify alignment** - Confirm SLO targets reflect user expectations before proceeding
4. **Plan monitoring** - Design golden signal dashboards and alerting
5. **Reduce toil** - Identify repetitive tasks and propose bounded improvements for review
6. **Review resilience** - Identify failure-mode coverage and recovery evidence using tabletop exercises and isolated synthetic fixtures; record gaps in RTO/RPO evidence.

## Reference Guide

Load detailed guidance based on context:

| Topic | Reference | Load When |
|-------|-----------|-----------|
| SLO/SLI | `references/slo-sli-management.md` | Defining SLOs, calculating error budgets |
| Error Budgets | `references/error-budget-policy.md` | Managing budgets, burn rates, policies |
| Burn-rate examples | `references/burn-rate-examples.md` | Multi-window service-scoped alerts and golden-signal queries |

## Constraints

### MUST DO
- Define quantitative SLOs (e.g., 99.9% availability)
- Calculate error budgets from SLO targets
- Monitor golden signals (latency, traffic, errors, saturation)
- Review postmortems when incident history is relevant
- Measure toil and track reduction progress
- Prioritize reversible toil reduction; propose automation for operator review
- Review failure scenarios using tabletop exercises and isolated tests
- Balance reliability with feature velocity

### MUST NOT DO
- Set SLOs without user impact justification
- Alert on symptoms without actionable runbooks
- Treat a fixed toil percentage as a universal target; agree on local capacity goals
- Skip postmortems or assign blame
- Bypass deliberate human approval for consequential operations
- Deploy without capacity planning
- Ignore error budget exhaustion
- Build systems that can't degrade gracefully

## Output Templates

When implementing SRE practices, provide:
1. SLO definitions with SLI measurements and targets
2. Monitoring/alerting configuration (Prometheus, etc.)
3. Prioritized toil-reduction proposals
4. Runbooks with clear remediation steps
5. Brief explanation of reliability impact

## Concrete Examples

### SLO Definition & Error Budget Calculation

```
# 99.9% time-based availability SLO over a 30-day window
# Allowed downtime: (1 - 0.999) * 30 * 24 * 60 = 43.2 minutes/month
# Error budget (request-based): 0.001 * total_requests

# Example: 10M requests/month → 10,000 error budget requests
# If 5,000 errors consumed in week 1 → 50% budget burned in 25% of window
# → Trigger error budget policy: freeze non-critical releases
```

Upstream source maintained by [@jeffallan](https://github.com/jeffallan), Principal Consultant at [Synergetic Solutions](https://synergetic.solutions)

[Documentation](https://jeffallan.github.io/claude-skills/skills/devops/sre-engineer/)
