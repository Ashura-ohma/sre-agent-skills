# GitLab CI/CD (adapted upstream principles)

Operate only on authorized repositories and synthetic or approved read-only environments. Use reviewable proposals for live changes; no credentials, sensitive data, intrusive tests or autonomous production operations. Verify claims using scoped evidence.

## Core Principles (from GitLab CI/CD best-practices survey)

1. **`workflow:rules` is the master switch** — decide once, at the top, whether a pipeline should exist at all (push vs MR vs schedule vs API/trigger). Prevents duplicate pipelines from the same commit (e.g. branch pipeline + MR pipeline both firing) via `$CI_OPEN_MERGE_REQUESTS` / `$CI_MERGE_REQUEST_DRAFT` checks.
2. **`needs` over `stages` for DAG** — declare exact job dependencies with `needs:` instead of relying on stage ordering. Use `needs: []` only for independent checks; the artifact-build/publish job must depend on all required validation and test gates. Optimize the critical path, not every job.
3. **Cache vs artifacts are different things** — cache = reusable dependencies (key it off the lockfile, add `fallback_keys` so new branches don't start cold); artifacts = build outputs consumed by later jobs or humans (set `expire_in`, use `expose_as` for reviewer-facing files). Keep separate cache keys for protected vs unprotected refs.
4. **Reuse via `extends` + hidden jobs first, CI/CD components second** — components take typed `inputs` and should be pinned to a tag/SHA (never a moving `~latest`), documented, and treated as a supply-chain dependency if sourced externally.
5. **Environments are first-class objects** — declare `environment:name/url/deployment_tier`, use `on_stop`/`auto_stop_in` for ephemeral review apps, `resource_group` to serialize deploys to the same target, and protected environments + `manual_confirmation` for production.
6. **Prefer short-lived credentials; protected and masked variables are not a substitute for least privilege** — prefer OIDC to cloud providers over static keys; use HashiCorp Vault integration with scoped roles, bound claims, and short TTLs. Be careful with `CI_JOB_TOKEN` scope (limit the allow-list) and treat MRs from forks as untrusted.
7. **Runner blast radius** — register runners at the narrowest scope that works (project < group < instance). Docker executor without `privileged` mode is the default; privileged/DinD only on isolated, ephemeral runners. Split protected and unprotected jobs onto separate runner pools/tags.
8. **Build images without long-lived root daemons** — prefer BuildKit rootless over classic privileged DinD (kaniko is archived and unmaintained; plan a migration if pipelines still use it); pass secrets via mount-type (`--mount=type=secret`), not `ARG`/`ENV`; record full commit SHA and content digest; do not assume a mutable tag identifies an immutable artifact; generate SBOM and sign images (cosign/notation) after build.
9. **MR pipelines are where checks matter** — prefer merged-results pipelines (test the merge of source+target, not just source) and merge trains for high-throughput repos, over relying on branch pipelines.
10. **Report everything GitLab can render** — `artifacts:reports:junit` for test results, `coverage_report` (Cobertura) for MR diff coverage annotations vs the `coverage:` regex for the summary badge, Code Quality reports, and screenshots/videos/logs as artifacts for UI/E2E failures. The MR widget is the primary feedback surface — optimize for it.

## Common Patterns

### Merge request pipelines only (no duplicate branch pipelines)
```yaml
workflow:
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
```

### Matrix builds
```yaml
test:
  stage: test
  parallel:
    matrix:
      - NODE_VERSION: ["22", "24"]
        OS: [ubuntu, alpine]
  image: node:${NODE_VERSION}-${OS}
```

### Reusable CI/CD component (pinned, not ~latest)
```yaml
include:
  - component: gitlab.com/my-org/ci-components/deploy@1.4.2
    inputs:
      environment: production
      k8s-namespace: app-prod
```

### Parent/child (monorepo) pipeline
```yaml
trigger-backend:
  trigger:
    include: backend/.gitlab-ci.yml
    strategy: mirror        # parent status mirrors child's real status
  rules:
    - changes: [backend/**/*]
```


[Gate regression fixture](pipeline-example.yml): a build must wait for both validation and tests; review the actual merged configuration with CI Lint before use.
