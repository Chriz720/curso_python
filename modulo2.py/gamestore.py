from pathlib import Path

import pandas as pd

caminho_csv = Path(__file__).resolve().parent / "loja.csv"
df = pd.read_csv(caminho_csv, encoding="utf-8")
print(df)