# Modelo de ameaças: Três Alertas Vivo

## Superfícies

Vitrine estática no GitHub Pages, núcleo Python local e arquivos de dados do
recorte. Sem servidor próprio, sem conta, sem coleta de dado pessoal.

| Ameaça | Controle | Teste |
|---|---|---|
| Entrada maliciosa quebra a regra | Validação de tipo e faixa no núcleo, erro declarado | Testes unitários e fuzz de 3000 entradas |
| Dado externo injeta marcação na interface | Sem innerHTML; texto sempre por textContent | Gate de contrato e QA visual |
| Fonte vence e o número apodrece | Validade 2027-02-28 com gate que falha ao vencer | Workflow de frescor |
| Segredo vaza no repositório | Gitleaks, TruffleHog, secret scanning e push protection | Workflows de secret scan |
| Dependência vulnerável | Dependabot, pip-audit, dependency review e SBOM | CI de dependências |
| Cópia silenciosa do repositório | Canário de detecção plantado e conferido sem acesso | Workflow canary-trava |
| Console poluído esconde erro real | Console silencioso como gate | console-check e QA visual |

## N/A justificados

Autenticação, sessão e banco de dados: superfície inexistente nesta entrega
local e estática. HIL físico: só onde o tipo pede, com roteiro e ressalva
no repositório.

Tripwire de detecção (nunca acessar): https://canarytokens.com/stuff/articles/about/vyran2uctcyc6c2w1ks1mw5w6/submit.aspx

## Catálogo A57 a A64 aplicado a este dashboard

| Item | Leitura para este produto | Controle ou N/A de superfície |
|---|---|---|
| A57 catálogo autoritativo | Matriz viva acima, revisada a cada mudança de recorte | Este documento e o CI |
| A58 ASVS por risco | Vitrine estática sem conta: entrada é filtro e CSV importado | Validação do CSV, sem HTML montado com dado externo |
| A59 LLM e agente | Sem IA, sem agente e sem MCP neste produto | N/A por superfície inexistente, declarado |
| A60 KEV e inventário | Dependências Python de desenvolvimento inventariadas | Dependabot, pip-audit, Socket e SBOM |
| A61 SLSA e proveniência | Release é o Pages a partir da main protegida | Actions fixadas por SHA e actions.lock |
| A62 cloud, K8s, IoT, mobile, desktop | Só dashboard web responsivo, sem nuvem própria | N/A nas demais superfícies, web coberta pelo gate visual |
| A63 humano e social | Risco é leitura errada de aviso simultâneo | Validade por aviso e recorte declarado na tela |
| A64 detecção e resposta | Cópia indevida, queda e dado vencido precisam aparecer | Canário A49, uptime horário, frescor e INCIDENT-RESPONSE.md |
