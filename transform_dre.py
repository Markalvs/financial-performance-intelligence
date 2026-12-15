
import pandas as pd

# Carregar dados
df = pd.read_csv("dre_gerdau_2025.csv")

# Padronizar nomes das colunas
df.columns = [
    "empresa",
    "data_referencia",
    "codigo_conta",
    "descricao_conta",
    "valor",
    "moeda",
    "escala"
]

# Converter data
df["data_referencia"] = pd.to_datetime(
    df["data_referencia"]
)

# Garantir tipo numérico
df["valor"] = pd.to_numeric(
    df["valor"],
    errors="coerce"
)

# Converter valores de milhares para milhões
df["valor_milhoes"] = df["valor"] / 1000

# Remover espaços desnecessários
df["empresa"] = df["empresa"].str.strip()
df["descricao_conta"] = df["descricao_conta"].str.strip()

# Exportar dados tratados
df.to_csv(
    "dre_gerdau_2025_tratado.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Transformação concluída!")
print(df.head(10))
print("\nArquivo exportado: dre_gerdau_2025_tratado.csv")

print("\nVerificação dos dados:")
print("Valores ausentes:", df.isnull().sum().sum())
print("Registros duplicados:", df.duplicated().sum())
print("Total de registros:", len(df))
print("Tipos de dados:")
print(df.dtypes)