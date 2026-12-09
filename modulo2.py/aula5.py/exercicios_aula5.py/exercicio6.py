from pathlib import Path

import pandas as pd

pasta_aula = Path(__file__).resolve().parent.parent
arquivo_entrada = pasta_aula / "vendas.csv"
arquivo_saida = pasta_aula / "vendas_acima_20.csv"

vendas = pd.read_csv(arquivo_entrada, encoding="utf-8")
vendas["valor_total"] = vendas["quantidade"] * vendas["preco_unitario"]

vendas_acima_20 = vendas[vendas["valor_total"] > 20]
vendas_acima_20.to_csv(arquivo_saida, index=False, encoding="utf-8")

print("Vendas com valor total superior a R$ 20:")
print(vendas_acima_20.to_string(index=False))
print(f"Vendas acima de R$ 20 salvas em: {arquivo_saida}")