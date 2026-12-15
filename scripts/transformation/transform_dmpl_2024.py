import pandas as pd

# Carregar dados
df = pd.read_csv("dmpl_gerdau_2024.csv")

# Padronizar colunas
df.columns = [
    "empresa",
    "data_referencia",
    "data_inicio",
    "data_fim",
    "componente",
    "codigo_conta",
    "descricao_conta",
    "valor",
    "moeda",
    "escala"
]

# Converter datas
df["data_referencia"] = pd.to_datetime(df["data_referencia"])
df["data_inicio"] = pd.to_datetime(df["data_inicio"])
df["data_fim"] = pd.to_datetime(df["data_fim"])

# Converter valores
df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

# Converter milhares para milhões
df["valor_milhoes"] = df["valor"] / 1000

# Limpar textos
colunas_texto = [
    "empresa",
    "componente",
    "descricao_conta"
]

for coluna in colunas_texto:
    df[coluna] = df[coluna].str.strip()

# Exportar
df.to_csv(
    "dmpl_gerdau_2024_tratado.csv",
    index=False,
    encoding="utf-8-sig"
)

# Validar
print("Transformação da DMPL 2024 concluída!")
print(df.head(10))
print("\nValores ausentes:", df.isnull().sum().sum())
print("Duplicatas:", df.duplicated().sum())
print("Total de registros:", len(df))
print("Componentes:", df["componente"].nunique())
print("\nTipos de dados:")
print(df.dtypes)