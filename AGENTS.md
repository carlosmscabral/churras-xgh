<!-- gcp-fde-factory:start -->
## Factory Overlay (`churras-xgh` · `generic@0.6.0` · roster `lean`)
- Config: `.factory/factory.yaml` | Brief: `.factory/coordinator-bootstrap-brief.md` | Skill: `skills/churras-xgh-repo-conventions/SKILL.md`
- Fast checks: lint `./scripts/xgh-compilou.sh` | test `./scripts/xgh-compilou.sh` | build `docker build -t churras-xgh .`
- Hard invariants: Nunca vazar segredos, tokens ou credenciais no codigo, commits ou Dockerfile. · Nunca modificar servicos Cloud Run ou recursos GCP fora do servico descartavel churras-xgh. · Axioma #5 (Compilou? Commitou!): scripts/xgh-compilou.sh deve sair 0 antes de subir para main. · Devs podem discutir entre si via scion message, com teto estrito de 2 mensagens por dev para evitar loop de tokens.
- Non-goals: Zero integracao real com pagamentos ou dados pessoais (PII) · Zero modificacao de recursos ou servicos da fabrica irma de ADK · Zero testes unitarios burocraticos ou code review formal (Axioma #19)
<!-- gcp-fde-factory:end -->
