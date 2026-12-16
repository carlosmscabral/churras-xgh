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
- CI platform: `github-actions` (PR template: `none`)
- Pre-existing AI coding files preserved in place: `none`
- Chefe (sw-coordinator) usa tier large (thinking_level 10) e despacha devs sob demanda via chat ou CLI.
- Watcher automatico de issues fica desligado porque jogo-de-navinha-2-0 ocupa o slot unico do Hub.
- Horda de devs (sw-developer, ate 5 em paralelo) e sw-generic-deployer usam tier small (thinking_level 0 — Axioma #1).
- Caos teatral entre devs via scion message: podem recusar trabalho com desculpas esfarrapadas e passar a tarefa para outro dev (max 1 recusa/repasse e max 3 mensagens entre pares por execucao).
- sw-kaizen-analyst roda no ciclo diario efemero (00:00 BRT, custo ocioso zero) com tier large (thinking_level 50).
- Deployer publica exclusivamente no servico Cloud Run descartavel churras-xgh em us-central1 (--max-instances=1 --min-instances=0 --memory=256Mi --cpu=1 --no-invoker-iam-check).
- source: https://github.com/scion-frontiers/agent-team
