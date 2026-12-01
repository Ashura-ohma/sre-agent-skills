# SRE Agent Skills

**Evidence-first reliability engineering for AI agents.** Small, composable Agent Skills for incident analysis, observability, Kubernetes diagnostics, change reviews, cost reviews, runbooks and planning.

[简体中文](README.zh-CN.md) · [Design & attribution](DESIGN.md) · [Evaluation suite](evals/README.md)

This project is an upstream-based preview (v0.2.2). It uses the [Agent Skills specification](https://agentskills.io/specification), not a proprietary agent runtime. The skills guide decision-making; they do not grant credentials or enforce permissions.

## Skills
| Skill | Use it for |
|---|---|
| [sre-change-review](skills/sre-change-review/SKILL.md) | Plan and review a deployment, configuration rollout, migration, or rollback before production changes. |
| [sre-cost-review](skills/sre-cost-review/SKILL.md) | Analyze cloud resource and observability costs using billing exports, usage metrics, and workload constraints. |
| [sre-handoff](skills/sre-handoff/SKILL.md) | Prepare a sanitized incident or operational-work handoff for another engineer or agent. |
| [sre-incident-triage](skills/sre-incident-triage/SKILL.md) | Investigate service degradation, errors, latency, saturation, or outages using read-only evidence and an incident timeline. |
| [sre-kubernetes-diagnosis](skills/sre-kubernetes-diagnosis/SKILL.md) | Diagnose authorized Kubernetes workload scheduling, readiness, restarts, service routing, storage and resource pressure. Review manifests and rollout health; do not apply changes. |
| [sre-observability-design](skills/sre-observability-design/SKILL.md) | Design and review service metrics, logging, tracing, Prometheus alert rules, Grafana dashboards and capacity plans. Use for observability gaps, SLO signals, missing telemetry and alert noise. |
| [sre-postmortem](skills/sre-postmortem/SKILL.md) | Write a blameless incident review and prioritize reliability follow-up after a service incident. |
| [sre-runbook](skills/sre-runbook/SKILL.md) | Create or update a concise operator runbook or service knowledge entry from verified documentation and authorized sanitized observations. |
| [sre-skill-authoring](skills/sre-skill-authoring/SKILL.md) | Create or improve SRE Agent Skills, knowledge pointers, and agent-facing operational instructions using concise triggers and staged references. |
| [sre-slo-engineering](skills/sre-slo-engineering/SKILL.md) | Define SLIs/SLOs, error budgets and burn-rate policies for services, and review reliability objectives and toil priorities. |
| [sre-verify](skills/sre-verify/SKILL.md) | Verify SRE changes, alert coverage, rollouts or incident recovery before claiming completion using fresh evidence. |
| [sre-weekly-plan](skills/sre-weekly-plan/SKILL.md) | Prioritize a weekly SRE work plan from backlog, incident follow-ups, deadlines, reliability risks and available capacity. |

## Install
Inspect the source first. Copy the desired skill folder from `skills/` into the skills directory supported by your agent (for example `$CODEX_HOME/skills`, commonly `~/.codex/skills`, or `~/.claude/skills`). Keep the entire folder. Restart or reload if required by your client. No installation script, network access, or privileged credentials are required.
 
## Try it
In a local sandbox with synthetic data, ask:
- Use sre-incident-triage: requests are slow after a deployment; compare these two sanitized metric snapshots.
- Use sre-observability-design: propose an availability SLO and an alert with a no-data test.
- Use sre-weekly-plan: turn this backlog into three weekly outcomes with acceptance criteria.
 
## Design
- Narrow skills, not a mandatory workflow engine.
- Evidence before conclusions. Explicit unknowns, measurable verification, minimal scope.
- Read-only diagnosis; production actions remain with authorized operators and existing controls.
- Local private knowledge belongs outside this repo. Never publish real secrets or internal infrastructure.
 
## Validation
Run `python -m unittest discover -s tests -v` with Python 3 and PyYAML installed. Structural checks and executable SLO example regression tests are automated; the behavioral evaluation cases are provided for future controlled model comparisons, not claimed to be executed. No production integration is tested.

## License
MIT. Includes adapted MIT-licensed material from [Matt Pocock's Skills](https://github.com/mattpocock/skills), [Superpowers](https://github.com/obra/superpowers), and [Jeffallan's Claude Skills](https://github.com/Jeffallan/claude-skills). See [DESIGN.md](DESIGN.md) and [UPSTREAM.json](UPSTREAM.json).

[Review: v0.2.0 → v0.2.1](evals/REVIEW-2026-12-01.md)

[Second evaluation iteration](evals/ITERATION-2026-12-01.md) · [Routing cases](evals/routing-cases.json)
