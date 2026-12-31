# Matriz de testes: Três Alertas Vivo

| Camada | Como é exercitada | Evidência |
|---|---|---|
| Unidade | Regra de negócio em `src/`, casos de fronteira | `tests/` no CI |
| Contrato | Conteúdo, frescor, sem innerHTML, sem travessão | `scripts/quality.py` |
| Cobertura | Limiar mínimo sobre `src/` | coverage no CI |
| Mutação | Mutante dirigido precisa morrer | `scripts/mutation_check.py` |
| Fuzz | 3000 entradas estranhas determinísticas | `scripts/fuzz_check.py` |
| Performance | Orçamento de núcleo e vitrine | `scripts/perf_budget.py` |
| Visual e acessibilidade | 3 larguras, overflow, rótulos, capturas | QA visual no CI |
| Console | Silêncio ao abrir e interagir | console-check |
| SAST e segredos | CodeQL, Semgrep, Gitleaks, TruffleHog | workflows |
| Dependências e SBOM | pip-audit, Dependabot, CycloneDX | CI |
| Rollback | Drill com RTO medido | drill-rollback |
| Ataque por IA Aplicada | Entrada adversarial no fuzz e no contrato | fuzz e qualidade |

N/A por superfície inexistente: HIL físico fora do tipo IoT, teste de carga
de servidor próprio inexistente, e2e de conta inexistente.
