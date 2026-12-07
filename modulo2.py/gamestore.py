from pathlib import Path

import pandas as pd

caminho_csv = Path(__file__).with_name("loja.csv")
df = pd.read_csv(caminho_csv)
print(df)