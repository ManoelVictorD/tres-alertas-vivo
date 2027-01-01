# Três Alertas Vivo

Dashboard completo que cruza calor, baixa umidade e tempestade por lugar e validade, com filtros, séries, ranking, mapa esquemático e tabela exportável.

**Vitrine:** https://manoelvictord.github.io/tres-alertas-vivo/
**Tipo:** BI & Dashboards · **Licença:** MIT · **Custo:** zero

## A dor

Em 26/12/2026 seis estados estavam sob calor, baixa umidade e tempestade ao mesmo tempo, com validades diferentes por aviso.

## Fonte e recorte

INMET, avisos vigentes em 26/12/2026: calor até 28/12 às 18h em 2.257 municípios, 16 estados e DF; umidade de 20% a 30% até 28/12 às 22h; tempestades no Sul, conforme análise de 26/12/2026. Dados conferidos em 31/12/2026, com validade de revisão até
2027-02-28; vencida a validade, o gate de frescor falha alto e pede
revisão da fonte. O que a fonte não publica aparece como não publicado ou
nulo, nunca como zero inventado.

## Como usar

Abra a vitrine e use a ferramenta no navegador: nenhum dado sai da máquina,
nenhuma senha é pedida. O núcleo de regra em Python fica em `src/`, com a
mesma regra da interface, e roda com `python -m unittest discover -s tests`.

## Verificação

Testes unitários e de contrato, cobertura com limiar, mutação dirigida, fuzz
determinístico, lint, tipos, orçamento de performance, QA visual em três
larguras com console silencioso, CodeQL, Semgrep, Gitleaks, TruffleHog, SBOM
e Scorecard no CI. Matriz de camadas e N/A justificados em `docs/TESTES.md`.

## Segurança

Modelo de ameaças em `THREAT-MODEL.md`, relato privado de vulnerabilidade
habilitado e dependências vigiadas pelo Dependabot. Cybersecurity aqui é
prática verificável, não selo decorativo.

<!-- tripwire de detecção: https://canarytokens.com/stuff/articles/about/vyran2uctcyc6c2w1ks1mw5w6/submit.aspx -->
