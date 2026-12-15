
import pandas as pd

# Carregar os dados extraídos
df = pd.read_csv("dre_gerdau_2025.csv")

# 1. Verificar dimensões
print("DIMENSÕES:")
print("Linhas:", df.shape[0])
print("Colunas:", df.shape[1])

# 2. Verificar valores ausentes
print("\nVALORES AUSENTES:")
print(df.isnull().sum())

# 3. Verificar duplicados
print("\nREGISTROS DUPLICADOS:")
print(df.duplicated().sum())

# 4. Verificar tipos de dados
print("\nTIPOS DE DADOS:")
print(df.dtypes)

# 5. Estatísticas da coluna de valores
print("\nESTATÍSTICAS DOS VALORES:")
print(df["VL_CONTA"].describe())

# 6. Verificar contas contábeis
print("\nCONTAS CONTÁBEIS:")
print(df[["CD_CONTA", "DS_CONTA"]].to_string(index=False))
