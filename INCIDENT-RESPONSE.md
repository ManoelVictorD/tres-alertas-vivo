# Resposta a incidente: Três Alertas Vivo

Dashboard estático de cruzamento de calor, umidade e tempestade,
publicado no GitHub Pages, sem servidor próprio, sem conta e sem dado
pessoal. Incidente aqui é vitrine fora do ar, dado errado no ar,
segredo vazado no repositório ou dependência comprometida.

## Detecção

Uptime horário conferindo página, dashboard e security.txt ao vivo
com issue automática de alerta; CI vermelho no HEAD; frescor
reprovando quando a validade de revisão de 2027-02-28 vencer;
alertas de Dependabot, secret scanning e code scanning no GitHub;
canário A49 como tripwire de cópia indevida do repositório.

## Triagem

Classifique antes de agir: disponibilidade (Pages ou deploy),
integridade do dado (número sem fonte ou vencido apresentado como
atual), confidencialidade (segredo ou dado pessoal onde não devia) e
supply chain (dependência ou Action comprometida). Dado errado no ar
é o incidente mais grave deste produto, porque decisão de calor e
tempestade se apoia nele.

## Contenção e correção

Dado errado: corrija `data/alertas.csv` e a fonte declarada, ou
retire o número marcando não divulgado, nunca deixe zero inventado.
Vitrine fora do ar: confira o run do Deploy Pages e republica a
main boa. Segredo vazado: revogue e rotacione primeiro, remova do
HEAD depois, e registre no THREAT-MODEL sem imprimir o valor.
Dependência comprometida: fixe a versão boa, rode pip-audit e o
Socket, e só então republica.

## Comunicação e pós-incidente

Avise pelo próprio repositório: issue do incidente com o que houve,
quando foi detectado, o que foi corrigido e o HEAD da correção.
Depois, transforme a causa em trava mecânica no CI ou no runbook na
mesma passada, para o mesmo erro não voltar silencioso.
