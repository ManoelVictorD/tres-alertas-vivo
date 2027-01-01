# Revisão de desenho contra requisitos de segurança, Três Alertas Vivo

Data: 2027-01-01. Referência: NIST SP 800-218, SSDF 1.1, PW.2 (A204).
Revisão feita por quem não montou o cruzamento, sobre o HEAD base,
apoiada no processo automatizado do CI (pytest, Ruff, CodeQL, ZAP e
gate de frescor da fonte).

O desenho trata aviso meteorológico como dado público com validade:
cada alerta carrega tipo dentro do recorte fechado calor, umidade e
tempestade, lugar e contagem de municípios; tipo fora do recorte
recusa o lote inteiro em vez de entrar silencioso no ranking. O que a
fonte não publica aparece como não publicado, nunca como zero
inventado. Nenhuma entrada de visitante é coletada e a importação de
arquivo, quando usada, é lida no navegador.

Risco identificado no modelo: manchete isolada de um aviso só levando
a decisão errada em dia de três fenômenos juntos. A resposta do
desenho é o cruzamento por lugar com leitura declarada no retorno.
Achado da revisão: a ramificação de lugar ausente não tinha prova;
entrou em teste nesta passada. Sem requisito descumprido.
