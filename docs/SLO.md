# SLO e recuperação, Três Alertas Vivo

## Ensaio de recuperação de desastre (DiRT), decisão de 2027-01-01

A204, ESP-10. A vitrine é página estática gerada de data/alertas.csv,
publicada no GitHub Pages, sem processo residente, sem banco e sem
dependência viva em tempo de leitura: 0 servidores próprios, 0 filas,
1 arquivo de dados versionado. Não há serviço em produção cuja
interrupção cause dano relevante a quem lê, nem componente próprio
para interromper em ensaio. N/A por superfície inexistente.

Gatilho nomeado: se o painel passar a buscar aviso em API própria em
tempo real ou a disparar notificação para assinantes, o ensaio DiRT
periódico nasce aqui com regras de engajamento, janela de menor
demanda, critério de parada imediata e papéis de comando, antes de
operar. Até lá, recuperação é republicar a página do commit anterior
e o gate de frescor reprova dado vencido em voz alta.
