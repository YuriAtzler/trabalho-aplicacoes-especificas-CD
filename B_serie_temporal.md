> **Sobre este prompt.** Este é um prompt consolidado, escrito depois, que descreve o
> notebook entregue. O trabalho foi feito com o Claude Code numa sessão iterativa:
> troca de base, mudança do instante da decisão e uma rodada de revisão por outra IA,
> com correção de um vazamento residual. As decisões metodológicas estão justificadas
> nas células de texto do notebook.

Dados: `dados/voos_ord_2015_2016.csv.gz`

Mesmo problema do `A_classificacao.ipynb`: a central de assistência a passageiros em
Chicago O'Hare precisa de quartos de hotel para os passageiros dos voos cancelados.
Agora a pergunta é feita por dia: todo domingo, o hotel parceiro fecha os blocos da
semana seguinte, e a central decide quantos pacotes garantir para cada dia.

Os mesmos custos: pacote garantido e não usado, R$ 1.000; voo cancelado sem pacote,
R$ 9.000. No Conjunto A, o hotel garantia no máximo 30 pacotes por dia: aqui se decide
o tamanho desse bloco diário.

Antes de qualquer import, em célula de texto: o problema, a tabela dos custos e as
cinco decisões preenchidas de novo, lado a lado com as do Conjunto A (unidade = um dia
de operação em ORD; instante = todo domingo, para os 7 dias seguintes; janela de
observação = a série até o domingo; janela de desempenho = cada um dos 7 dias;
população = todos os dias do horizonte). Declare também horizonte, intervalo e
atraso do backtest, e de onde vem cada um.

1. Some os voos cancelados por dia. Verifique explicitamente se existem datas
   faltantes e diga quantas são, as bordas da série e se há mais de 100 pontos e dois
   ciclos sazonais completos.
2. A série diária, a média móvel de 7 dias e o total mensal. Os 10 dias com mais
   cancelamentos, com o dia da semana. Um parágrafo sobre o que você vê.
3. Decomposição sazonal semanal na série crua e em log1p (a multiplicativa não aceita
   zeros), lado a lado, com a força da sazonalidade. Perfil semanal com barra de erro e
   a autocorrelação com 40 defasagens. Uma indicadora de feriados federais americanos,
   com o volume médio nesses dias contra os dias comuns.
4. Backtest de origem móvel com janela expansiva: primeira origem no primeiro domingo
   depois de 60% da série, uma origem por domingo, horizonte de 7 dias. Escreva a
   função de backtest de forma genérica.
5. Os quatro baselines no mesmo esquema (ingênuo, ingênuo sazonal, média móvel de 7
   dias e deriva), com MAE, RMSE, MAPE e MASE (MAE do modelo ÷ MAE do ingênuo sazonal),
   média e desvio entre as origens. Um gráfico de uma origem com as quatro previsões e
   o MAE por horizonte.
6. SARIMA com busca de parâmetros por AIC, feita só com os dados anteriores à primeira
   origem, nas duas escalas: série crua e log1p. Os dois na mesma função de backtest.
7. Para cada modelo, a diferença de MAE contra o ingênuo sazonal, origem a origem: média,
   desvio, intervalo de 95% e número de origens vencidas. A margem supera o acaso?
   Mostre também o erro por horizonte de todos os modelos, não só dos baselines, e diga
   o que ele implica para decidir no domingo a semana inteira.
8. A banda de 80% do modelo vencedor (intervalo de previsão, não de confiança), com a
   cobertura medida no backtest.
9. O quantil ótimo pelo custo, custo_falta / (custo_falta + custo_sobra), e o custo das
   políticas: não garantir nada, ingênuo sazonal, previsão central, quantil do modelo
   e quantil empírico dos erros das origens anteriores.
   Mostre, numa célula, quantos pacotes o quantil manda garantir num dia típico.
10. A curva de custo por quantil, marcando o quantil do custo e a mediana.
11. Conclusão com a tabela A × B (limiar contra quantil, por que os dois somam 1, o
    resultado em reais de cada um, avisando que os períodos são diferentes, e os
    limites) e a auditoria pelas seis perguntas da rubrica.

Entregue como notebook, com a explicação em células de texto e não em
comentários: antes de cada célula de código, uma célula de markdown
dizendo, em português, o que aquela etapa faz e por que ela é
necessária. Depois de cada célula que imprime números ou desenha um
gráfico, outra célula de markdown lendo o resultado: como interpretar
aquele número e o que seria um valor ruim. Escreva para quem está
aprendendo, tratando quem lê por "você". No código deixe só comentários
curtos de apoio. Nada dirigido ao professor nem sobre a condução da
aula.
