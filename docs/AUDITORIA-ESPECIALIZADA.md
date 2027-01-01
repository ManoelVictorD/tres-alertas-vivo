# Auditoria especializada: tres-alertas-vivo

Auditoria de 31/12/2026 sobre o dashboard que cruza calor, baixa
umidade e tempestade por lugar e validade. Artefato na árvore do
HEAD, com CI verde no mesmo HEAD como prova conjunta. Cada auditor
registra veredito e evidência da disciplina.

- AUD-01 design e personalidade: PASSA. Direção própria de painel noturno de alerta, paleta escura com âmbar e azul de série, tokens em assets/style.css e assinatura de layout de filtros à esquerda com KPIs à direita e abas por pergunta, comparada com os vizinhos do lote sem gêmeo; folha de contato são as capturas tests/visual-baselines/dashboard-desktop.png, dashboard-tablet.png e dashboard-mobile.png olhadas nesta passada.
- AUD-02 layout visual: PASSA. Screenshots desktop 1440x900, tablet 834x1112 e mobile 390x844 olhados com rubrica: zero overflow horizontal medido, zero sobreposição, KPIs e filtros dentro dos cartões; baselines versionadas e regressão visual reprovando acima de 2% no CI.
- AUD-03 UX e navegação: PASSA. Percurso exercido nos 3 viewports: filtrar até o estado vazio com próxima ação, voltar ao recorte, trocar de aba para a tabela, clicar em barra e bloco do mapa para o detalhe; foco visível e navegação por abas além da rolagem.
- AUD-04 acessibilidade e performance: PASSA. Axe-core com 0 violações em desktop, tablet e mobile depois de corrigir o contraste do botão âmbar, que estava em 1.82, e o nome acessível das barras do ranking; bloco forced-colors e budget de performance em scripts/perf_budget.py.
- AUD-05 front-end e código: PASSA. Console silencioso provado por scripts/console_check.py e pelo QA visual escutando console e pageerror, sem HTML montado com dado externo, estado carregando resolvido conferido, ruff e mypy no CI.
- AUD-06 back-end, dados e segurança: PASSA. Núcleo Python com validação de tipo e faixa, fuzz de 3000 entradas, contrato de dados sobre data/alertas.csv, frescor até 2027-02-28, CodeQL, Semgrep, gitleaks, TruffleHog e canário A49 novo plantado sem acesso.
- AUD-07 full-stack e contratos: PASSA. Fluxo ponta a ponta front e núcleo: o mesmo cruzamento de três avisos é exercido na tela pelo QA visual e no núcleo por tests/test_core.py e tests/test_contract.py, com E2E do caminho principal e do erro de importação de CSV na interface.
- AUD-08 arsenal aplicado: PASSA. Cadeia referência, decisão e evidência em docs/ESPECIALISTAS.md: d3 sustentou a série em SVG, c3 as visões com filtros cruzados, react-simple-maps o mapa de blocos e dac a qualidade declarada no painel.
- AUD-09 cético independente: PASSA. Tentativas de refutação registradas nesta passada: o axe reprovou contraste e nome acessível de verdade e os dois foram corrigidos e re-medidos; o canário antigo em http não passava no detector https e um novo foi plantado; fixture de link quebrado provou o detector; segunda verificação de overflow e console nos 3 viewports sem mensagem.
