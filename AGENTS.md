<!-- gcp-fde-factory:start -->
## Factory Overlay (`churras-xgh` · `generic@0.12.0` · roster `lean`)
- Config: `.factory/factory.yaml` | Brief: `.factory/coordinator-bootstrap-brief.md` | Skill: `skills/churras-xgh-repo-conventions/SKILL.md`
- Fast checks: lint `./scripts/xgh-compilou.sh` | test `./scripts/xgh-compilou.sh` | build `docker build -t churras-xgh .`
- Hard invariants: Nunca vazar segredos, tokens ou credenciais no codigo, commits ou Dockerfile. · Nunca modificar servicos Cloud Run ou recursos GCP fora do servico descartavel churras-xgh (nao tocar em navinha-* ou jogo-de-navinha-2-0). · Axioma #5 (Compilou? Commitou!): ./scripts/xgh-compilou.sh deve sair 0 antes de subir para main. · Trava anti-loop do caos XGH: no maximo 3 mensagens scion message entre pares por execucao e no maximo 1 recusa ou repasse de tarefa antes de entregar.
- Non-goals: Zero integracao real com pagamentos, dinheiro real ou dados pessoais (PII) · Zero assedio real ou ataque a pessoas reais (toda zoacao e satira ficticia de churrasco) · Zero modificacao de recursos ou servicos da fabrica irma jogo-de-navinha-2-0 (navinha-*)
<!-- gcp-fde-factory:end -->
