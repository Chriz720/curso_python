from pathlib import Path

import pandas as pd


# Tópico 05 - Análise de Dados com Pandas

# 1. Criando uma primeira tabela
dados = {
    "produto": ["Caderno", "Caneta", "Lápis"],
    "quantidade": [3, 10, 8],
}

exemplo = pd.DataFrame(dados)
print("=== PRIMEIRA TABELA ===")
print(exemplo)

# 2. Lendo o arquivo CSV
caminho_csv = Path(__file__).with_name("vendas.csv")
df = pd.read_csv(caminho_csv, encoding="utf-8")

print("\n=== DADOS DO ARQUIVO CSV ===")
print(df)

# 3. Conhecendo os dados
print("\n=== PRIMEIRAS CINCO LINHAS ===")
print(df.head())

print("\n=== QUANTIDADE DE LINHAS E COLUNAS ===")
print(df.shape)

print("\n=== NOMES DAS COLUNAS ===")
print(df.columns)

print("\n=== TIPOS DE DADOS E VALORES PREENCHIDOS ===")
df.info()

print("\n=== RESUMO ESTATÍSTICO ===")
print(df.describe())

print("\n=== QUANTIDADE DE PRODUTOS DIFERENTES ===")
print(df["produto"].nunique())

# 4. Selecionando colunas e filtrando linhas
print("\n=== UMA COLUNA: PRODUTO ===")
print(df["produto"])

print("\n=== DUAS COLUNAS: PRODUTO E QUANTIDADE ===")
print(df[["produto", "quantidade"]])

print("\n=== VENDAS COM QUANTIDADE MAIOR OU IGUAL A CINCO ===")
vendas_maiores = df[df["quantidade"] >= 5]
print(vendas_maiores)

print("\n=== VENDAS DO PRODUTO CADERNO ===")
print(df[df["produto"] == "Caderno"])

print("\n=== VENDAS DE ESCRITA COM QUANTIDADE MAIOR OU IGUAL A CINCO ===")
filtro = df[
    (df["categoria"] == "Escrita")
    & (df["quantidade"] >= 5)
]
print(filtro)

# 5. Identificando e preenchendo valores ausentes
print("\n=== VALORES AUSENTES POR COLUNA ===")
print(df.isna().sum())

print("\n=== LINHAS COM CATEGORIA AUSENTE ===")
print(df[df["categoria"].isna()])

df["categoria"] = df["categoria"].fillna("Não informada")

print("\n=== VALORES AUSENTES DEPOIS DO PREENCHIMENTO ===")
print(df.isna().sum())

# 6. Criando colunas e calculando indicadores
df["valor_total"] = df["quantidade"] * df["preco_unitario"]

print("\n=== VALOR TOTAL POR REGISTRO ===")
print(
    df[
        ["produto", "quantidade", "preco_unitario", "valor_total"]
    ]
)

faturamento = df["valor_total"].sum()
unidades = df["quantidade"].sum()
media_por_registro = df["valor_total"].mean()

print(f"\nFaturamento total: R$ {faturamento:.2f}")
print(f"Unidades vendidas: {unidades}")
print(f"Valor médio por registro: R$ {media_por_registro:.2f}")

# 7. Agrupando e ordenando dados
receita_por_produto = (
    df.groupby("produto")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== RECEITA POR PRODUTO ===")
print(receita_por_produto)

unidades_por_produto = (
    df.groupby("produto")["quantidade"]
    .sum()
    .sort_values(ascending=False)
)

print("\n=== UNIDADES VENDIDAS POR PRODUTO ===")
print(unidades_por_produto)

print("\n=== REGISTROS ORDENADOS PELO VALOR TOTAL ===")
print(df.sort_values("valor_total", ascending=False))

# 8. Salvando a análise em um novo arquivo CSV
caminho_analisado = Path(__file__).with_name("vendas_analisadas.csv")
df.to_csv(caminho_analisado, index=False, encoding="utf-8-sig")
print(f"\nArquivo {caminho_analisado.name} salvo.")

# 9. Exemplo completo da aula
df_completo = pd.read_csv(caminho_csv, encoding="utf-8")

print("\n=== EXEMPLO COMPLETO: PRIMEIRAS LINHAS ===")
print(df_completo.head())

print("\n=== EXEMPLO COMPLETO: VALORES AUSENTES ===")
print(df_completo.isna().sum())

df_completo["categoria"] = df_completo["categoria"].fillna("Não informada")
df_completo["valor_total"] = (
    df_completo["quantidade"] * df_completo["preco_unitario"]
)

print("\n=== EXEMPLO COMPLETO: INDICADORES ===")
print(f"Registros de venda: {len(df_completo)}")
print(f"Unidades vendidas: {df_completo['quantidade'].sum()}")
print(f"Faturamento: R$ {df_completo['valor_total'].sum():.2f}")

print("\n=== EXEMPLO COMPLETO: RECEITA POR PRODUTO ===")
print(
    df_completo.groupby("produto")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)

df_completo.to_csv(caminho_analisado, index=False, encoding="utf-8-sig")
print(f"\nArquivo {caminho_analisado.name} salvo pelo exemplo completo.")
