# SRE Agent Skills

**Evidence-first reliability engineering for AI agents.** Small, composable Agent Skills for incident analysis, observability, Kubernetes diagnostics, change reviews, cost reviews, runbooks and planning.

[简体中文](README.zh-CN.md) · [Design & attribution](DESIGN.md) · [Evaluation suite](evals/README.md)

This project is an early preview (v0.1.0). It uses the [Agent Skills specification](https://agentskills.io/specification), not a proprietary agent runtime. The skills guide decision-making; they do not grant credentials or enforce permissions.

## Skills
| Skill | Use it for |
|---|---|
| [sre-incident-triage](skills/sre-incident-triage/SKILL.md) | Investigate service degradation, errors, latency, saturation, or outages using read-only evidence and an incident timeline. |
| [sre-kubernetes-diagnosis](skills/sre-kubernetes-diagnosis/SKILL.md) | Diagnose Kubernetes workload health, scheduling, readiness, restart, service routing, or resource pressure in an authorized namespace. |
| [sre-observability-design](skills/sre-observability-design/SKILL.md) | Design or review Prometheus metrics, Grafana dashboards, SLOs, alerts, and telemetry coverage for service reliability. |
| [sre-change-review](skills/sre-change-review/SKILL.md) | Plan and review a deployment, configuration rollout, migration, or rollback before production changes. |
| [sre-cost-review](skills/sre-cost-review/SKILL.md) | Analyze cloud resource and observability costs using billing exports, usage metrics, and workload constraints. |
| [sre-runbook](skills/sre-runbook/SKILL.md) | Create or update a concise operator runbook or service knowledge entry from verified documentation and authorized sanitized observations. |
| [sre-postmortem](skills/sre-postmortem/SKILL.md) | Write a blameless incident review and prioritize reliability follow-up after a service incident. |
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
Run `python -m unittest discover -s tests -v` with Python 3 and PyYAML installed. Structural tests are automated; the behavioral evaluation cases are provided for future controlled model comparisons, not claimed to be executed. No production integration is tested.

## License
MIT. Original implementation inspired by [Matt Pocock's Skills](https://github.com/mattpocock/skills), [Superpowers](https://github.com/obra/superpowers), and [Jeffallan's Claude Skills](https://github.com/Jeffallan/claude-skills). See DESIGN.md.
