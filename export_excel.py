
import pandas as pd

# Arquivos de entrada e nomes das abas
arquivos = {
    "DRE": "dre_gerdau_2025_tratado.csv",
    "Ativo": "bpa_gerdau_2025_tratado.csv",
    "Passivo": "bpp_gerdau_2025_tratado.csv",
    "Fluxo_Caixa": "dfc_gerdau_2025_tratado.csv",
    "DMPL": "dmpl_gerdau_2025_tratado.csv",
    "DVA": "dva_gerdau_2025_tratado.csv"
}

arquivo_saida = "gerdau_financial_data_2025.xlsx"

# Criar arquivo Excel
with pd.ExcelWriter(arquivo_saida, engine="openpyxl") as writer:

    for aba, arquivo_csv in arquivos.items():
        df = pd.read_csv(arquivo_csv)
        df.to_excel(
            writer,
            sheet_name=aba,
            index=False
        )

print("Arquivo Excel criado com sucesso!")
print("Arquivo:", arquivo_saida)

# Conferir as abas criadas
excel = pd.ExcelFile(arquivo_saida)
print("\nAbas disponíveis:")
print(excel.sheet_names)


print("\nVALIDAÇÃO DO ARQUIVO EXCEL")

for aba in excel.sheet_names:
    df = pd.read_excel(arquivo_saida, sheet_name=aba)

    print(f"\n{aba}")
    print("Registros:", len(df))
    print("Colunas:", len(df.columns))
    print("Valores ausentes:", df.isnull().sum().sum())
