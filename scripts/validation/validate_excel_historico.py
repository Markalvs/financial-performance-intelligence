import pandas as pd
from pathlib import Path

# Diretório raiz
ROOT_DIR = Path(__file__).resolve().parents[2]

# Arquivo Excel
arquivo = (
    ROOT_DIR
    / "data"
    / "consolidated"
    / "gerdau_financial_data_2024_2025.xlsx"
)

# Carregar abas
abas = pd.read_excel(arquivo, sheet_name=None)

for nome, df in abas.items():

    print(f"\n--- {nome} ---")
    print("Registros:", len(df))
    print("Colunas:", len(df.columns))
    print("Valores ausentes:", df.isnull().sum().sum())
    print("Duplicatas:", df.duplicated().sum())

    print("\nRegistros por exercício:")
    print(
        df["data_referencia"]
        .value_counts()
        .sort_index()
    )

print("\nValidação concluída!")