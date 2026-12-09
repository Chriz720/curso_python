import pandas as pd

dados = {
    "produto": ["Caderno", "Caneta", "Lápis"], # Há 3 produtos diferentes
    "quantidade": [3, 10, 8],
    "preco_unitario": [12.50, 2.00, 1.50]
}

exemplo = pd.DataFrame(dados)
print(exemplo)