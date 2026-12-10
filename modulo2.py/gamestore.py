from pathlib import Path

import pandas as pd


caminho_csv = Path(__file__).resolve().parent / "loja.csv"
vendas = pd.read_csv(caminho_csv, encoding="utf-8")

# Exercicio 01 - Explorando e manipulando os dados
print("Exercicio 01 - Explorando e manipulando os dados")
print(f"Quantidade de registros: {len(vendas)}")
print(
    f"Primeiro jogo: {vendas.iloc[0]['jogo']} - "
    f"R$ {vendas.iloc[0]['preco']:.2f}"
)

novo_jogo = pd.DataFrame(
    [
        {
            "jogo": "Hollow Knight",
            "categoria": "Metroidvania",
            "quantidade": 6,
            "preco": 59.90,
        }
    ]
)
vendas = pd.concat([vendas, novo_jogo], ignore_index=True)
vendas.loc[vendas["jogo"] == "Minecraft", "preco"] = 89.90

nomes_jogos = vendas["jogo"].tolist()
print("\nNomes dos jogos cadastrados:")
for nome in nomes_jogos:
    print(f"- {nome}")

# Exercicio 02 - Filtrando informacoes
jogos_rpg = vendas.loc[vendas["categoria"] == "RPG"]
jogos_abaixo_100 = vendas.loc[vendas["preco"] < 100]
jogos_10_ou_mais_vendidos = vendas.loc[vendas["quantidade"] >= 10]
jogos_rpg_acima_180 = vendas.loc[
    (vendas["categoria"] == "RPG") & (vendas["preco"] > 180)
]

print("\nExercicio 02 - Filtrando informacoes")
consultas = [
    ("Jogos da categoria RPG", jogos_rpg),
    ("Jogos com preco inferior a R$ 100,00", jogos_abaixo_100),
    ("Jogos com pelo menos 10 unidades vendidas", jogos_10_ou_mais_vendidos),
    ("Jogos RPG com preco superior a R$ 180,00", jogos_rpg_acima_180),
]

for titulo, jogos in consultas:
    print(f"\n{titulo}:")
    print(jogos.to_string(index=False))

# Exercicio 03 - Calculando o faturamento
vendas["faturamento"] = vendas["quantidade"] * vendas["preco"]

print("\nExercicio 03 - Faturamento por jogo")
print(vendas[["jogo", "faturamento"]].to_string(index=False))

# Exercicio 04 - Relatorio de vendas
indice_mais_vendido = vendas["quantidade"].idxmax()
indice_maior_faturamento = vendas["faturamento"].idxmax()

relatorio = {
    "total_unidades": int(vendas["quantidade"].sum()),
    "media_unidades": float(vendas["quantidade"].mean()),
    "faturamento_total": float(vendas["faturamento"].sum()),
    "faturamento_medio": float(vendas["faturamento"].mean()),
    "jogo_mais_vendido": vendas.loc[indice_mais_vendido, "jogo"],
    "jogo_maior_faturamento": vendas.loc[indice_maior_faturamento, "jogo"],
}

print("\nExercicio 04 - Relatorio de vendas")
print(f"Total de unidades vendidas: {relatorio['total_unidades']}")
print(f"Media de unidades por jogo: {relatorio['media_unidades']:.2f}")
print(f"Faturamento total da loja: R$ {relatorio['faturamento_total']:.2f}")
print(f"Faturamento medio por registro: R$ {relatorio['faturamento_medio']:.2f}")
print(f"Jogo mais vendido: {relatorio['jogo_mais_vendido']}")
print(f"Jogo com maior faturamento: {relatorio['jogo_maior_faturamento']}")

# O jogo mais vendido nao necessariamente gera o maior faturamento: o preco
# unitario tambem influencia o resultado (faturamento = quantidade * preco).

# Desafio extra - Consulta por categoria
categoria_informada = input("\nInforme uma categoria para consultar: ").strip()
filtro_categoria = (
    vendas["categoria"].str.casefold() == categoria_informada.casefold()
)
jogos_da_categoria = vendas.loc[filtro_categoria]

print(f"\nDesafio extra - Categoria: {categoria_informada}")
if not jogos_da_categoria.empty:
    print(
        jogos_da_categoria[
            ["jogo", "quantidade", "faturamento"]
        ].to_string(index=False)
    )
    print(
        "Total de unidades vendidas: "
        f"{int(jogos_da_categoria['quantidade'].sum())}"
    )
    print(
        "Faturamento total da categoria: "
        f"R$ {jogos_da_categoria['faturamento'].sum():.2f}"
    )
else:
    print("Nenhum jogo encontrado para essa categoria.")
