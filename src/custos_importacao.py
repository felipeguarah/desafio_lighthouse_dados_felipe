import pandas as pd
from pathlib import Path

# caminhos
input_file = Path("../data/raw/produtos.json")
output_file = Path("../data/processed/produtos_tratados.csv")

# ler JSON
df = pd.read_json(input_file)

# selecionar e renomear colunas
# ajuste os nomes da esquerda conforme estiverem no seu JSON
df = df.rename(columns={
    "id": "product_id",
    "name": "product_name",
    "actual_category": "category",
    "date": "start_date",
    "price": "usd_price"
})

# manter somente as colunas finais
df = df[["product_id", "product_name", "category", "start_date", "usd_price"]]

# converter tipos
df["product_id"] = pd.to_numeric(df["product_id"], errors="coerce").astype("Int64")
df["product_name"] = df["product_name"].astype("string")
df["category"] = df["category"].astype("string")
df["start_date"] = pd.to_datetime(df["start_date"], errors="coerce").dt.date
df["usd_price"] = pd.to_numeric(df["usd_price"], errors="coerce")

# salvar CSV
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print(df.head())
print(f"Arquivo salvo em: {output_file}")

print(df.info())
print(df.head())