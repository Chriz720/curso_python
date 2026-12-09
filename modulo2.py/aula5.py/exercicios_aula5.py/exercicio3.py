from pathlib import Path

import pandas as pd

arquivo_csv = Path(__file__).resolve().parent.parent / "vendas.csv"
df = pd.read_csv(arquivo_csv, encoding="utf-8")

df["valor_total"] = df["quantidade"] * df["preco_unitario"]

acima_de_20 = df[df["valor_total"] > 20]
print("Registros com valor total superior a R$ 20:")
print(acima_de_20[["produto", "valor_total"]])

print("\nRegistros de caneta:")
canetas = acima_de_20[acima_de_20["produto"].str.strip().str.casefold() == "caneta"]
print(canetas[["produto", "valor_total"]])