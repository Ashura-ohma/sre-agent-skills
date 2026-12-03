# Second iteration: executable Prometheus fixtures and routing

Previous v0.2.1 confirmed nine local tests, but the PromQL had not been executed. This pass adds a fixed synthetic Prometheus rule fixture and four scenarios: sustained abnormal ratio vs sparse/idle traffic, failed scrape vs missing telemetry, target disappearance, and counter reset. It also adds actual per-service multi-window burn-rate pairs (1h/5m, 6h/30m, 3d/6h) and separates these examples into an on-demand reference.

Local Python test suite now contains 11 tests; the two new tests verify example/fixture agreement and scoped burn-rate window structure. They do not execute PromQL. The binary download on the local executor was interrupted by network approval; repository CI includes a checksum-verified pinned Prometheus 3.5.0 tool and executes promtool checks and fixtures. CI result must be read before claiming those tests pass. No live infrastructure touched.

Added eight synthetic positive and negative routing cases and a marginal-benefit stopping rule. Independent model inference remains unavailable after prior client startup errors. A later real evaluation should compare no-skill, upstream and adapted skill on the same model/settings, not infer quality from number of files.

Stop changing the text solely to create more content: from here the most valuable next signal is independent model behavior and actual operator feedback.
