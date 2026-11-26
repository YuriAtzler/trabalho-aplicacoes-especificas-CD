> **Sobre este prompt.** Este é um prompt consolidado, escrito depois, que descreve o
> notebook entregue. O trabalho foi feito com o Claude Code numa sessão iterativa:
> troca de base, mudança do instante da decisão e uma rodada de revisão por outra IA,
> com correção de um vazamento residual. As decisões metodológicas estão justificadas
> nas células de texto do notebook.

Dados: `dados/voos_ord_2015_2016.csv.gz`

O arquivo tem as partidas do aeroporto de Chicago O'Hare (ORD) em 2015 e 2016,
recortadas dos arquivos mensais de pontualidade do BTS. Cada linha é um voo
programado. A coluna `Cancelled` indica se ele foi cancelado.

O negócio é este: uma central de assistência a passageiros em ORD precisa de quartos
de hotel para os passageiros em conexão dos voos cancelados. Um hotel parceiro permite
garantir um pacote (bloco de quartos e traslado de um voo) até 2 horas antes da
partida, a preço de contrato. Se o voo cancela sem pacote garantido, tudo é comprado na
hora.

Premissas de negócio (assumidas para o exercício):
- Pacote garantido e não usado (o voo saiu): R$ 1.000.
- Voo cancelado sem pacote garantido: R$ 9.000.
- O hotel garante no máximo 30 pacotes por dia.

Antes de qualquer import, em célula de texto: o problema, a tabela dos dois custos, as
cinco decisões (unidade de análise = um voo; instante da decisão = 2 horas antes da
partida programada; janela de observação = a grade do voo e a operação de ORD até esse
instante; janela de desempenho = o próprio voo; população elegível = todas as partidas
de ORD) e por que esta base serve, incluindo as bases descartadas.

1. Linhas, colunas, faltantes por coluna (do maior para o menor) e a prevalência do
   cancelamento. Uma exploração voltada à decisão: taxa por companhia, por hora
   programada e por mês.
2. Verifique quais colunas só existem depois da partida, comparando a taxa de
   faltantes entre cancelados e não cancelados. Me avise de cada suspeita com a
   justificativa, inclusive as que parecem dado de grade e não são.
3. As variáveis mais úteis vêm da operação do próprio dia. Mostre a diferença entre
   usar a taxa de cancelamento do dia inteiro e usar só as partidas programadas até 2
   horas antes. ATENÇÃO: nenhuma variável pode usar partidas posteriores ao instante
   da decisão, nem o próprio voo. Uma partida programada pouco antes da decisão pode
   ainda não ter saído nem sido cancelada: só considere conhecido o desfecho de
   partidas programadas até 1 hora antes da decisão, e limite o atraso de cada partida
   ao que se via no instante da decisão. Mostre a verificação explícita para um voo.
4. Validação temporal, não aleatória: origem móvel com janela expansiva, 6 blocos de
   teste de dois meses em 2016, reportando média e desvio-padrão.
5. Na mesma validação: classe majoritária; regra de negócio ("garantir quando mais de
   10% das partidas das últimas 3 horas foram canceladas"), tratada como classificador
   binário; regressão logística com todo o pré-processamento dentro de um Pipeline;
   gradient boosting; e o mesmo gradient boosting só com informação da véspera. Tabela
   única com AUC-ROC e AUC-PR (média e desvio), precisão, recall e pacotes garantidos.
   Diga se a diferença entre boosting e logística supera o desvio-padrão.
6. Não reequilibre as classes. Confira a calibração das probabilidades por faixa.
7. Matriz de confusão com os quadrantes rotulados em linguagem de negócio; precisão,
   recall, F1 e acurácia, cada um com uma frase para a central; ROC e precisão-recall
   lado a lado; tabela de decis com lift.
8. Derive o limiar pelo custo e varra o limiar de 0,01 a 0,99, com a curva de
   resultado financeiro contra "nunca garantir". Compare as políticas: limiar 0,50,
   limiar de lucro máximo, limiar do custo e limiar do custo com a capacidade de 30
   pacotes por dia. Mostre precisão e recall em função do limiar.
9. Importância das variáveis por permutação, lembrando que ela descreve o modelo, não a
   causa.
10. Recomendação em 5 linhas para a coordenação da central, sem jargão, e a auditoria
    do resultado pelas seis perguntas da rubrica.

Entregue como notebook, com a explicação em células de texto e não em
comentários: antes de cada célula de código, uma célula de markdown
dizendo, em português, o que aquela etapa faz e por que ela é
necessária. Depois de cada célula que imprime números ou desenha um
gráfico, outra célula de markdown lendo o resultado: como interpretar
aquele número e o que seria um valor ruim. Escreva para quem está
aprendendo, tratando quem lê por "você". No código deixe só comentários
curtos de apoio. Nada dirigido ao professor nem sobre a condução da
aula.
