
import pandas as pd

# Carregar dados
df = pd.read_csv("dfc_gerdau_2025.csv")

# Padronizar colunas
df.columns = [
    "empresa",
    "data_referencia",
    "codigo_conta",
    "descricao_conta",
    "valor",
    "moeda",
    "escala"
]

# Converter tipos
df["data_referencia"] = pd.to_datetime(df["data_referencia"])
df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

# Converter milhares para milhões
df["valor_milhoes"] = df["valor"] / 1000

# Remover espaços desnecessários
df["empresa"] = df["empresa"].str.strip()
df["descricao_conta"] = df["descricao_conta"].str.strip()

# Exportar dados tratados
df.to_csv(
    "dfc_gerdau_2025_tratado.csv",
    index=False,
    encoding="utf-8-sig"
)

# Validar dados
print("Transformação da DFC concluída!")
print(df.head(10))
print("\nValores ausentes:", df.isnull().sum().sum())
print("Duplicatas:", df.duplicated().sum())
print("Total de registros:", len(df))
print("\nTipos de dados:")
print(df.dtypes)
