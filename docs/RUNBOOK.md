# Runbook de operação: tres-alertas-vivo

Dashboard estático que cruza calor, baixa umidade e tempestade por
lugar e validade, publicado no GitHub Pages a partir da branch main,
com núcleo Python em `src/tres_alertas.py` e recorte em
`data/alertas.csv`. Não há servidor próprio, banco nem conta.

## Subida e publicação

A subida é o push para a main: o workflow Deploy Pages monta `_site`
com `index.html`, `assets/` e `.well-known/security.txt`, e publica
com include-hidden-files para o security.txt não sumir do artefato.
Antes de subir, rode `python -m unittest discover -s tests`,
`python scripts/quality.py`, `python scripts/contrato_dados.py` e
`python scripts/check-links.py`. Republicação manual: Actions,
Deploy Pages, Run workflow na main.

## Saúde e sinais

Saúde é o uptime.yml de hora em hora conferindo a página, o
`assets/dashboard.js` com a função serieSvg e o security.txt ao
vivo, mais o CI verde no HEAD e o frescor válido até 2027-02-28.
Sinal de alerta: issue automática de monitoramento, CI vermelho em
qualidade ou visual, axe com violação grave e o workflow de frescor
reprovando quando a validade de revisão vencer. A fonte declarada é
o INMET de 26/12/2026; número vencido apresentado como atual é o
sinal mais grave deste produto.

## Diagnóstico de incidente

Página fora do ar: confira o último run do Deploy Pages e o status
do GitHub Pages antes de mexer no código. Dashboard abre vazio:
confira o console do navegador, a vitrine foi feita para console
silencioso e o console-check reproduz; depois confira se os dados
embutidos em `assets/dashboard.js` e o `data/alertas.csv` batem com
o contrato. Filtro ou importação quebrando: reproduza com CSV no
formato nome,categoria,valor e leia a mensagem de erro de importação
na tela. Número errado: volte à fonte declarada em
`docs/METODOLOGIA.md`, nunca ajuste o número sem fonte.

## Rollback

Rollback é republicar o commit anterior bom: identifique o último
HEAD com CI verde, reverta o commit defeituoso com um novo commit
de reversão na main e deixe o Deploy Pages republicar. Nunca force
push na main protegida. O drill em `scripts/drill_rollback.py` roda
no CI medindo o RTO do procedimento. Depois do rollback, confirme
no ar título, KPIs e security.txt, e rode o uptime manualmente por
workflow_dispatch.

## Escalação e contatos

Escalação é o dono do repositório, Manoel Victor Duarte, pelo canal
do SECURITY.md e do security.txt publicado. Falha de segurança
relatada por pesquisador entra pelo reporte privado do GitHub. Se o
problema for da plataforma, a escalação é o status do GitHub e a
espera da recuperação, sem contorno que esconda dado vencido.
