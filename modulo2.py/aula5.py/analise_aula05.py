from pathlib import Path

import pandas as pd

""" dados = {
    "produto": ["Caderno", "Caneta", "Lápis"],
    "quantidade": [3, 10, 8]
}

exemplo = pd.DataFrame(dados)
print(exemplo) """

caminho_csv = Path(__file__).with_name("vendas.csv")
df = pd.read_csv(caminho_csv)
print(df)