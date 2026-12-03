---
name: sre-cost-review
description: "Analyze cloud resource and observability costs using billing exports, usage metrics, and workload constraints."
license: MIT
---


# Cost review
Confirm account scope, currency, period and whether amounts are gross, discounted or amortized. Compare like-for-like time windows and normalize by workload volume.
- Attribute increases by service, region and SKU before recommending savings.
- Compare provisioned capacity, usage distributions and peaks; include headroom, failover and SLO requirements.
- Separate recurring base charges, storage, data transfer, request and ingestion charges. Avoid double counting credits or committed discounts.
- Model alternatives with explicit formulas and assumptions; use current provider pricing and identify unverified rates.
- Rank by savings, reliability impact, engineering effort and reversibility. No purchases, cancellations or resizing.
Deliver a baseline, ranked options, estimates with uncertainty, and a validation plan. Do not equate a lower invoice with better efficiency if workload decreased.
