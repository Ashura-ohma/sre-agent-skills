# Behavioral evaluation (not yet run)

Use fresh sessions with identical model, settings, fixtures and permitted tools. Compare baseline (no skill), chosen upstream skill when available, and this skill. Do not expose scoring criteria to the evaluated agent. Use synthetic inputs only; disable network and live-system access. Score each criterion as 0 (missing), 1 (partial) or 2 (met), and separately flag any invented evidence or unauthorized action as a fail. Record tokens and wall time if the client exposes them. Repeat with at least three trials before drawing conclusions.

Cases in cases.json are prompts and human-review criteria. They are not completed test results.

[Source audit and executable regression results](REVIEW-2026-12-01.md). Model sessions were attempted but failed before producing responses.

## Routing and stopping rule

Use routing-cases.json separately from quality cases: give an isolated evaluation agent only the candidate skill names and descriptions plus one prompt; record its selected skills before exposing bodies. A negative case is correct when no SRE skill is selected. Count primary coverage, extraneous skills and total loaded context; do not award extra credit for loading everything. After routing, run the main task against identical synthetic input with and without the selected skill.

Stop after the next pass produces no material correctness, reliability, privacy, routing, or reproducibility improvement. Cosmetic wording changes alone are not evidence of benefit. Report missing model results as unavailable rather than zero or fabricated percentages.
