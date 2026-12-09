from pathlib import Path

import pandas as pd

arquivo_csv = Path(__file__).resolve().parent.parent / "vendas.csv"
df = pd.read_csv(arquivo_csv, encoding="utf-8")

total_por_produto = (
    df.groupby("produto", as_index=False)["quantidade"]
    .sum()
    .sort_values("quantidade", ascending=False)
)

print(total_por_produto)
print("\nProduto líder:", total_por_produto.iloc[0]["produto"])
