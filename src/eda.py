import duckdb
import pandas as pd

# Lendo Excel
df = pd.read_csv("data/raw/vendas_2023_2024.csv")

# Rodando SQL
resultado = duckdb.query("""
    SELECT 
        *
    FROM df
    
    
""").to_df()

print(resultado)