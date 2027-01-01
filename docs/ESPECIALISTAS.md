# Especialistas e arsenal aplicado: tres-alertas-vivo

Vereditos por departamento (A110) sobre o dashboard que cruza calor,
umidade e tempestade, amarrados ao HEAD pela árvore do commit e pelo
CI verde. Revisão de 31/12/2026.

| Departamento | Veredito | Evidência neste produto |
|---|---|---|
| ESP-01 Produto e requisitos | PASSA | Dor nomeada dos três avisos simultâneos, KPIs com fonte e validade, critério testável em tests/test_core.py |
| ESP-02 Arquitetura | PASSA | Núcleo Python puro em src/tres_alertas.py espelhado pela interface, dados separados em data/alertas.csv |
| ESP-03 UX e design | PASSA | Filtros que cruzam todas as visões, abas por pergunta, estados carregando, vazio e erro de importação |
| ESP-04 Front-end | PASSA | HTML semântico, sem HTML montado com dado externo, texto por textContent e importação de CSV validada |
| ESP-05 Back-end e API | PASSA | Núcleo local com contrato testado; sem servidor público, a regra roda igual em Python e na tela |
| ESP-06 Dados e BI | PASSA | Dashboard completo com KPIs, filtros cruzados, série, distribuição, mapa, ranking e tabela exportável, contrato de dados executável |
| ESP-07 Mobile e PWA | PASSA | Mobile 390 conferido no gate visual sem overflow, alvos de toque nas abas e nos blocos do mapa |
| ESP-08 Desktop | N/A | Superfície inexistente: sem aplicativo desktop neste produto |
| ESP-09 IoT e embarcado | N/A | Superfície inexistente: sem aparelho, firmware ou sensor |
| ESP-10 Cloud, DevOps e SRE | PASSA | Pages por workflow, uptime horário, drill de rollback com RTO e runbook específico |
| ESP-11 Segurança ofensiva | PASSA | ZAP baseline agendado contra o dashboard ao vivo com fail_action true e gate de alerta HIGH |
| ESP-12 Defensiva e AppSec | PASSA | CodeQL, Semgrep, gitleaks, TruffleHog, pre-commit, secret scanning e push protection |
| ESP-13 Privacidade, LGPD e governança de IA Aplicada | PASSA | Zero coleta, CSV importado fica no navegador, sem IA decidindo pela pessoa |
| ESP-14 QA em todas as camadas | PASSA | Matriz em docs/TESTES.md com unidade, contrato, cobertura, mutação, fuzz, axe, visual e console |
| ESP-15 Performance | PASSA | Orçamento em scripts/perf_budget.py e tempo de renderização do recorte mostrado na tela |
| ESP-16 Acessibilidade | PASSA | Axe sem violações em 3 viewports após corrigir contraste e nome acessível, bloco forced-colors no CSS |
| ESP-17 Código limpo | PASSA | Ruff e mypy reprovando no CI, módulos curtos e sem TODO órfão |
| ESP-18 Documentação e DX | PASSA | README com dor, fonte e recorte; metodologia e matriz de testes versionadas |
| ESP-19 Release e supply chain | PASSA | Actions fixadas por SHA com actions.lock, Dependabot pip e actions, Socket, SBOM CycloneDX |
| ESP-20 Observabilidade e incidente | PASSA | Uptime com issue de alerta, INCIDENT-RESPONSE.md e runbook de subida, saúde, diagnóstico, rollback e escalação |
| ESP-21 Dados, ML e IA Aplicada | N/A | Superfície inexistente: sem modelo, sem ML e sem inferência; cruzamento determinístico testável |

## Arsenal aplicado

Arsenal é para aplicar. Cada referência abaixo sustentou uma decisão
deste produto, com a evidência nomeada no repositório. Referências
de 31/12/2026 vêm da fila A108 da varredura do arsenal.

| Referência estudada | Decisão que ela sustentou | Evidência no produto |
|---|---|---|
| d3/d3 | Gramática de visualização sob medida em SVG para a série temporal | assets/dashboard.js, função serieSvg |
| c3js/c3 (A108) | Dashboard declarativo com múltiplas visões e filtros cruzados | abas, filtros e ranking em index.html e assets/dashboard.js |
| zcreativelabs/react-simple-maps (A108) | Mapa esquemático por blocos clicáveis com drill-down | mapa de tiles e detalhe em assets/dashboard.js |
| bruin-data/dac (A108) | Qualidade, frescor e metodologia declarados no painel | aba Metodologia e qualidade em index.html |

N/A nomeado: referência de 3D imersivo da varredura A108 não se aplica
a este tipo sem superfície 3D; identidade e acessibilidade dela entram
pelos critérios A92/A100/A101 já aplicados na vitrine.
