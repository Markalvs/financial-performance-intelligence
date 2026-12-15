import pandas as pd
from pathlib import Path

# Diretório raiz do projeto
ROOT_DIR = Path(__file__).resolve().parents[2]

# Diretórios dos dados tratados
DATA_DIR = ROOT_DIR / "data" / "processed"

# Arquivo de saída
OUTPUT_DIR = ROOT_DIR / "data" / "consolidated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "gerdau_financial_data_2024_2025.xlsx"

# Demonstrações financeiras
demonstracoes = {
    "DRE": "dre",
    "Ativo": "bpa",
    "Passivo": "bpp",
    "Fluxo_Caixa": "dfc",
    "DMPL": "dmpl",
    "DVA": "dva"
}

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    for aba, prefixo in demonstracoes.items():

        arquivos = []

        for ano in ["2024", "2025"]:

            caminho = (
                DATA_DIR / ano /
                f"{prefixo}_gerdau_{ano}_tratado.csv"
            )

            df = pd.read_csv(caminho)
            arquivos.append(df)

        df_historico = pd.concat(
            arquivos,
            ignore_index=True
        )

        df_historico.to_excel(
            writer,
            sheet_name=aba,
            index=False
        )

        print(f"{aba}: {len(df_historico)} registros")

print("\nConsolidação histórica concluída!")
print(f"Arquivo: {OUTPUT_FILE}")