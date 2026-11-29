# Coordinator Standby Brief (`sw-coordinator`)

- Factory config: `.factory/factory.yaml` (confirmed by `carlosmscabral`)
- Pack: `generic@0.6.0` | Preset: `lean` | Autonomy: `standard` | Deploy: `cloud-run`
- Harness config prefix for ALL spawned workers: `harness_config_prefix=sw` (pass `--harness-config sw-<harness>` on every `scion start`)
- Scope: `repository root` | Git hosting: `native_github`
- Enabled roles: `coordinator, developer, generic-deployer`
- Disabled roles (do not spawn): `code-reviewer, test-engineer, security-auditor, eng-manager, architect, investigator, kaizen-analyst, qa-tester, researcher, doc-writer, release-notes, web-builder`
- Open Wave-0 modernization gaps: `0` | Seeded Wave-1 tasks: `0`

## First-Turn Standby Gate
1. Read `.factory/factory.yaml` and `AGENTS.md`.
2. Post a concise readiness summary in Scion Chat listing Wave-1 tasks, active roster preset, and open Wave-0 items.
3. Do NOT spawn workers or open PRs yet. Run `sciontool status blocked` until the Product Owner approves execution.
