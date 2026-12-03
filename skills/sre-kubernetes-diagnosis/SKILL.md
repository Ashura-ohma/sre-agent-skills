---
name: sre-kubernetes-diagnosis
description: "Diagnose authorized Kubernetes workload scheduling, readiness, restarts, service routing, storage and resource pressure. Review manifests and rollout health; do not apply changes."
license: MIT
---


# Kubernetes Specialist

**SRE scope:** confirm the authorized environment, owner, time window and scope. Use read-only observations or isolated synthetic fixtures. Do not collect credentials or customer data. Return proposed changes as reviewable diffs; live modifications require separate operator approval. Do not run exploit reproduction, intrusive tests, or live fault injection.


## When to Use This Skill

- Deploying workloads (Deployments, StatefulSets, DaemonSets, Jobs)
- Configuring networking (Services, Ingress, NetworkPolicies)
- Managing configuration (ConfigMaps, Secrets, environment variables)
- Setting up persistent storage (PV, PVC, StorageClasses)
- Creating Helm charts for application packaging
- Troubleshooting cluster and workload issues
- Implementing security best practices

## Core Workflow

1. **Analyze requirements** — Understand workload characteristics, scaling needs, security requirements
2. **Design architecture** — Choose workload types, networking patterns, storage solutions
3. **Review manifests** — Propose declarative diffs with workload-specific resources and meaningful health checks
4. **Review security** — Flag excessive permissions and propose least-privilege designs for separately authorized review
5. **Validate** — Inspect relevant rollout conditions, pod status and sanitized events. Use time-bounded observations; present rollback as a proposal only.

## Reference Guide

Load detailed guidance based on context:

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Official docs | https://kubernetes.io/docs/home/ | An API or behaviour not covered here; read the docs for the version the project pins |
| Workloads | `references/workloads.md` | Deployment, StatefulSet and Job design examples |
| Diagnosis | `references/diagnosis.md` | Pending, NotReady, restart and service-routing decision tree |

## Constraints

### MUST DO
- Use declarative YAML manifests (avoid imperative kubectl commands)
- Derive resource requests and limits from evidence and workload needs; do not blindly impose CPU limits
- Choose readiness, liveness and startup probes based on actual failure modes
- Use secrets for sensitive data (never hardcode credentials)
- Apply least privilege RBAC permissions
- Implement NetworkPolicies for network segmentation
- Use namespaces for logical isolation
- Label resources consistently for organization
- Document configuration decisions in annotations

### MUST NOT DO
- Deploy to production without resource limits
- Store secrets in ConfigMaps or as plain environment variables
- Use default ServiceAccount for application pods
- Allow unrestricted network access (default allow-all)
- Run containers as root without justification
- Skip health checks (liveness/readiness probes)
- Use latest tag for production images
- Expose unnecessary ports or services

## Common YAML Patterns

### Deployment with resource limits, probes, and security context

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: my-app
  namespace: my-namespace
  labels:
    app: my-app
    version: "1.2.3"
spec:
  replicas: 3
  selector:
    matchLabels:
      app: my-app
  template:
    metadata:
      labels:
        app: my-app
        version: "1.2.3"
    spec:
      serviceAccountName: my-app-sa   # never use default SA
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
        fsGroup: 2000
      containers:
        - name: my-app
          image: my-registry/my-app:1.2.3   # never use latest
          ports:
            - containerPort: 8080
          resources:
            requests:
              cpu: "100m"
              memory: "128Mi"
            limits:
              cpu: "500m"
              memory: "512Mi"
          livenessProbe:
            httpGet:
              path: /healthz
              port: 8080
            initialDelaySeconds: 15
            periodSeconds: 20
          readinessProbe:
            httpGet:
              path: /ready
              port: 8080
            initialDelaySeconds: 5
            periodSeconds: 10
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: true
            capabilities:
              drop: ["ALL"]
          envFrom:
            - secretRef:
                name: my-app-secret   # pull credentials from Secret, not ConfigMap
```

## Validation Commands

After deploying, verify health and security posture:

```bash
# Watch rollout complete
kubectl rollout status deployment/my-app -n my-namespace --timeout=30s

# Stream pod events to catch crash loops or image pull errors
kubectl get pods -n my-namespace

# Inspect a specific pod for failures
kubectl describe pod <pod-name> -n my-namespace

# Check container logs
kubectl logs <pod-name> -n my-namespace --previous --tail=100   # use --previous for crashed containers

# Verify resource usage vs. limits
kubectl top pods -n my-namespace

```

## Output Templates

When implementing Kubernetes resources, provide:
1. Complete YAML manifests with proper structure
2. Proposed least-privilege requirements, if relevant
3. Observed health evidence and explicit unknowns
4. Brief explanation of design decisions and security considerations

Upstream source maintained by [@jeffallan](https://github.com/jeffallan), Principal Consultant at [Synergetic Solutions](https://synergetic.solutions)

[Documentation](https://jeffallan.github.io/claude-skills/skills/infrastructure/kubernetes-specialist/)
