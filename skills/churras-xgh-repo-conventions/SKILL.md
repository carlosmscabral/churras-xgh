---
name: churras-xgh-repo-conventions
description: Repository commands, Git Flow rules, and absorbed conventions for churras-xgh.
---

# Repository Conventions (`churras-xgh`)

## 1. Canonical Repository Commands
- Lint command: `./scripts/xgh-compilou.sh`
- Test command: `./scripts/xgh-compilou.sh`
- Build command: `docker build -t churras-xgh .`
- E2E command: `see pack verification gate`
- source: https://github.com/GoogleCloudPlatform/scion

## 2. Git Flow and Absorbed Rules
- Base branch: `main`
- Branch naming pattern: `xgh/<issue>-<slug>`
- Commit convention: `xgh-compilou-subiu`
- CI platform: `none` (PR template: `none`)
- Pre-existing AI coding files preserved in place: `none`
- Chefe (sw-coordinator) usa tier large (gemini-4-neon-medium, thinking_level 10) e cobra os devs no cron de 2 min encerrando em 1 turno quando ocioso.
- Horda de devs (sw-developer, ate 5 em paralelo) e sw-generic-deployer usam tier small (gemini-4-hydrogen-low, thinking_level 0 — Axioma #1).
- Devs discutem entre si via scion message (teto de 2 mensagens por dev para evitar loop infinito de tokens).
- Deployer publica exclusivamente no servico Cloud Run descartavel churras-xgh em us-central1 (--max-instances=1 --memory=256Mi --cpu=1 --allow-unauthenticated).
- source: https://github.com/scion-frontiers/agent-team
