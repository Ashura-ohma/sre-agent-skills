---
name: sre-runbook
description: "Create or update a concise operator runbook or service knowledge entry from verified documentation and authorized sanitized observations."
license: MIT
---


# Runbook
Prefer a small index pointing to authoritative service-specific documents. Use stable service names and distinguish environments. Keep facts separate from historical decisions and hypotheses.
Include owner, environment, dependencies, symptom, safe observation steps, expected signals, escalation path and verification criteria. Explain why a check matters, not just its syntax.
Use placeholders for identifiers and never store credentials, internal endpoints, customer records or raw sensitive logs in public artifacts. Describe access requirements without embedding secrets.
For any mutation, specify prerequisites, explicit approval, impact and rollback as an operator-reviewed plan; do not execute. Mark stale or unverified facts, include source and date, and avoid inventing missing architecture.
Keep the main page short. Link deeper references only when needed. If a command or example cannot be verified, label its status.
