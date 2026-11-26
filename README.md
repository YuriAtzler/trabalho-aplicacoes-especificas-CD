# Trabalho — Aplicações Específicas em Ciência de Dados

Trabalho extraclasse da disciplina (Especialização em Ciência de Dados e IA ·
Antonio Meneghetti Faculdade): **o mesmo custo, dois instrumentos**.

O problema: a central de assistência a passageiros em Chicago O'Hare garante quartos
de hotel para os passageiros de voos cancelados. Garantir um pacote que não é usado
custa R$ 1.000; não ter garantido e o voo cancelar custa R$ 9.000.

| Arquivo | O que é |
|---|---|
| `A_classificacao.ipynb` + `A_classificacao.md` | Conjunto A: cada voo vai cancelar? Limiar pelo custo (0,10) |
| `B_serie_temporal.ipynb` + `B_serie_temporal.md` | Conjunto B: quantos voos cancelam por dia? Quantil pelo custo (0,90) |
| `dados/voos_ord_2015_2016.csv.gz` | as 557.618 partidas de ORD em 2015–2016 (BTS) |
| `dados/extrair_ord.py` | como esse recorte foi feito a partir dos arquivos mensais do BTS |

Os notebooks rodam a partir da raiz deste repositório, com o ambiente `~/.venvs/cdia-amf`.

## Refazer o recorte dos dados (opcional)

```
mkdir -p dados/brutos_bts && cd dados/brutos_bts
for y in 2015 2016; do for m in $(seq 1 12); do
  curl -O "https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_${y}_${m}.zip"
done; done
cd ../.. && python dados/extrair_ord.py dados/brutos_bts dados/voos_ord_2015_2016.csv.gz
```
