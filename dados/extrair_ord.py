"""Extrai das 24 bases mensais do BTS só as partidas de Chicago O'Hare (ORD)."""
import glob
import sys
import zipfile

import pandas as pd

pasta, saida = sys.argv[1], sys.argv[2]
colunas = ["FlightDate", "Reporting_Airline", "Tail_Number", "Flight_Number_Reporting_Airline",
           "Origin", "Dest", "CRSDepTime", "DepTime", "DepDelay", "TaxiOut", "CRSArrTime",
           "Cancelled", "CancellationCode", "Diverted", "CRSElapsedTime", "Distance",
           "WeatherDelay"]
partes = []
total = 0
for arq in sorted(glob.glob(f"{pasta}/*.zip")):
    with zipfile.ZipFile(arq) as z:
        nome = [n for n in z.namelist() if n.endswith(".csv")][0]
        with z.open(nome) as f:
            df = pd.read_csv(f, usecols=colunas, dtype={"CancellationCode": str, "Tail_Number": str},
                             low_memory=False)
    total += len(df)
    df = df[df["Origin"] == "ORD"]
    partes.append(df)
    print(arq.split("/")[-1], len(df), flush=True)
base = pd.concat(partes, ignore_index=True)
base = base[colunas].sort_values(["FlightDate", "CRSDepTime"]).reset_index(drop=True)
base.to_csv(saida, index=False, compression="gzip")
print("total EUA:", total, "| ORD:", len(base))
