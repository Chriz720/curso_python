from pathlib import Path

import pandas as pd

arquivo_csv = Path(__file__).resolve().parent.parent / "vendas.csv"
df = pd.read_csv(arquivo_csv, encoding="utf-8")

exemplo = df.copy()
exemplo["valor_total"] = exemplo["quantidade"] * exemplo["preco_unitario"]

print(exemplo[["produto", "valor_total"]])