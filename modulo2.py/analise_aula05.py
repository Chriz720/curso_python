import pandas as pd

dados = {
    "produto": ["Caderno", "Caneta", "Lápis"],
    "quantidade": [3, 10, 8]
}

exemplo = pd.DataFrame(dados)
print(exemplo)