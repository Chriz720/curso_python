import pandas as pd

dados = {
    "produto": ["Caderno", "Caneta", "Lápis"],
    "quantidade": [3, 10, 8],
    "preco_unitario": [12.50, 2.00, 1.50]
}

exemplo = pd.DataFrame(dados)
exemplo["valor_total"] = exemplo["quantidade"] * exemplo["preco_unitario"]

print(exemplo[["produto", "valor_total"]])