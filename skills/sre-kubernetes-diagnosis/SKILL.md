---
name: sre-kubernetes-diagnosis
description: "Diagnose Kubernetes workload health, scheduling, readiness, restart, service routing, or resource pressure in an authorized namespace."
license: MIT
---


# Kubernetes diagnosis
Confirm the expected cluster context, namespace and workload. Read only the minimum authorized metadata, events, metrics and sanitized log excerpts required. Never collect Secret objects, credential values or unrelated workload data.
- Pending: distinguish scheduler resource constraints, storage binding and placement restrictions.
- Restarting: inspect termination reasons, recent changes and relevant container health evidence. Do not infer OOM from restart count alone.
- Not Ready: compare readiness conditions, service selectors and endpoint readiness. A running container is not necessarily receiving traffic.
- Slow: compare request/limit configuration with observed usage, latency and saturation. Account for throttling, autoscaling lag and dependency health.
- Rollout: compare desired, updated, available replicas and application health; dry-run and tests do not establish runtime readiness.
Keep investigation read-only. Recommend changes as reviewable diffs with scope, risk and rollback. Do not create privileged workloads, exec into containers, change access controls, or modify live cluster state.
Report the evidence source and timestamp, suspected cause, confidence and next diagnostic observation.
