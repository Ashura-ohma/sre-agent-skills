---
name: sre-postmortem
description: "Write a blameless incident review and prioritize reliability follow-up after a service incident."
license: MIT
---


# Postmortem
Collect verified timeline, impact window, detection and response events. Resolve conflicting timestamps or label uncertainty. Distinguish trigger, contributing conditions and recovery actions.
Describe customer impact in measurable terms when available; do not confuse unavailable telemetry with no impact. Avoid assigning blame or fabricating root causes.
For each corrective action specify owner, measurable done condition, priority and a proposed target date. Separate prevention, faster detection and reduced blast radius. Prefer a bounded number of actions tied to evidence.
Record unanswered questions and how they could be resolved. Redact identities, customer data and sensitive infrastructure details before any external sharing.
Deliver a draft for the incident owner to review; do not publish automatically.
