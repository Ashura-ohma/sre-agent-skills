---
name: sre-incident-triage
description: "Investigate service degradation, errors, latency, saturation, or outages using read-only evidence and an incident timeline."
license: MIT
---


# Incident triage
1. Establish the affected service, environment, time window, user impact, and incident owner. Separate reported symptoms from measured facts.
2. Compare current error rate, latency percentiles, traffic and saturation against a known healthy period; use consistent units and windows.
3. Correlate recent deployments or configuration changes with symptom onset. Check dependencies and distinguish coincidence from causation.
4. Rank at most three hypotheses. For each specify supporting evidence, contradicting evidence, and a low-risk observation that could distinguish it.
5. Recommend the smallest reversible mitigation and its success criterion; do not execute remediation without explicit authorization. If metrics are unavailable, report that gap rather than inventing observations.
6. Record UTC timestamps, source, scope, and confidence. Hand off unresolved questions and a next update time.

Deliver: impact, observed evidence, likely causes, proposed next checks, mitigation options, and verification status.

For ambiguous causes, read [pattern analysis and hypothesis testing](references/systematic-debugging.md).
