import pandas as pd
import zipfile

arquivo_zip = "dfp_cia_aberta_2024.zip"

with zipfile.ZipFile(arquivo_zip, "r") as zip_ref:
    arquivo_csv = [
        nome for nome in zip_ref.namelist()
        if nome.endswith("dfp_cia_aberta_DMPL_con_2024.csv")
    ][0]

    with zip_ref.open(arquivo_csv) as arquivo:
        df = pd.read_csv(arquivo, sep=";", encoding="latin1")

# Filtrar Gerdau S.A.
df["CD_CVM"] = df["CD_CVM"].astype(str).str.zfill(6)

df_gerdau = df[
    (df["CD_CVM"] == "003980") &
    (df["ORDEM_EXERC"] == "ÚLTIMO")
].copy()

# Selecionar colunas, preservando COLUNA_DF
colunas = [
    "DENOM_CIA",
    "DT_REFER",
    "DT_INI_EXERC",
    "DT_FIM_EXERC",
    "COLUNA_DF",
    "CD_CONTA",
    "DS_CONTA",
    "VL_CONTA",
    "MOEDA",
    "ESCALA_MOEDA"
]

df_gerdau = df_gerdau[colunas]

# Exportar
df_gerdau.to_csv(
    "dmpl_gerdau_2024.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Extração da DMPL 2024 concluída!")
print(df_gerdau.head(10))
print("\nTotal de registros:", len(df_gerdau))
print("Duplicatas:", df_gerdau.duplicated().sum())
print("\nComponentes:", df_gerdau["COLUNA_DF"].nunique())