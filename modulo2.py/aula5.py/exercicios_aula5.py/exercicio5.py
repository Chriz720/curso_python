from pathlib import Path

import pandas as pd

arquivo_csv = Path(__file__).resolve().parent.parent / "vendas.csv"
df = pd.read_csv(arquivo_csv, encoding="utf-8")

df["categoria"] = df["categoria"].fillna("Não informada")
df["faturamento"] = df["quantidade"] * df["preco_unitario"]

faturamento_por_categoria = (
    df.groupby("categoria", as_index=False)["faturamento"]
    .sum()
    .sort_values("faturamento", ascending=False)
)

print(faturamento_por_categoria)