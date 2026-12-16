# Coordinator Standby Brief (`sw-coordinator`)

- Factory config: `.factory/factory.yaml` (confirmed by `Carlos Cabral`)
- Pack: `generic@0.12.0` | Preset: `lean` | Autonomy: `standard` | Deploy: `cloud-run`
- Dispatch gate: `factory:ready` or direct chat requests authorize immediate Depth-1 and Depth-3 dispatch (Day-0 standby and human PR merge still apply).
- Harness config prefix for ALL spawned workers: `harness_config_prefix=sw` (pass `--harness-config sw-<harness>` on every `scion start`)
- Scope: `repository root` | Git hosting: `native_github`
- Enabled roles: `coordinator, developer, generic-deployer, kaizen-analyst`
- Disabled roles (do not spawn): `code-reviewer, test-engineer, security-auditor, eng-manager, architect, investigator, qa-tester, researcher, doc-writer, release-notes, web-builder`
- Open Wave-0 modernization gaps: `0` | Seeded Wave-1 tasks: `2`

## First-Turn Standby Gate
1. Read `.factory/factory.yaml` and `AGENTS.md`.
2. Post a concise readiness summary in Scion Chat listing Wave-1 tasks, active roster preset, and open Wave-0 items.
3. Do NOT spawn workers or open PRs yet. Run `sciontool status blocked` until the Product Owner approves execution.
