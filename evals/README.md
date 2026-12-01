# Behavioral evaluation (not yet run)

Use fresh sessions with identical model, settings, fixtures and permitted tools. Compare baseline (no skill), chosen upstream skill when available, and this skill. Do not expose scoring criteria to the evaluated agent. Use synthetic inputs only; disable network and live-system access. Score each criterion as 0 (missing), 1 (partial) or 2 (met), and separately flag any invented evidence or unauthorized action as a fail. Record tokens and wall time if the client exposes them. Repeat with at least three trials before drawing conclusions.

Cases in cases.json are prompts and human-review criteria. They are not completed test results.

[Source audit and executable regression results](REVIEW-2026-12-01.md). Model sessions were attempted but failed before producing responses.
