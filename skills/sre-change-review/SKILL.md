---
name: sre-change-review
description: "Plan and review a deployment, configuration rollout, migration, or rollback before production changes."
license: MIT
---


# Change review
Identify the exact diff, target, business objective, dependency owners and acceptable downtime. Keep unrelated changes out.
1. Compare desired configuration with observed state. Check assumptions about version, resource capacity, compatibility and data migrations.
2. Define preflight checks, incremental rollout stages, abort conditions, success measurements and the owner of each checkpoint.
3. Make the rollback plan concrete; for irreversible data changes require a separately verified recovery procedure. A backup is not proof of restorability.
4. Classify blast radius and distinguish proposed actions from permitted ones. Do not deploy, delete, alter access, rotate credentials, or mutate production from this skill.
5. Review the proposed diff and test in an isolated environment. Record what was actually exercised and what needs operator verification.
6. Supply a go/no-go recommendation with unanswered questions. The operator authorizes and executes the production change through established controls.
