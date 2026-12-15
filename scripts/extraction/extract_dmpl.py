
import pandas as pd
import zipfile
from pathlib import Path

arquivo_zip = "dfp_cia_aberta_2025.zip"
arquivo_csv = "dfp_cia_aberta_DMPL_con_2025.csv"
arquivo_saida = "dmpl_gerdau_2025.csv"

# Ler arquivo original
with zipfile.ZipFile(arquivo_zip, "r") as zip_ref:
    with zip_ref.open(arquivo_csv) as arquivo:
        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="latin1"
        )

# Filtrar Gerdau S.A.
gerdau = df[
    (df["CD_CVM"].astype(str).str.zfill(6) == "003980") &
    (df["ORDEM_EXERC"] == "ÚLTIMO")
].copy()

# Preservar dimensões da DMPL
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

dmpl_gerdau = gerdau[colunas].copy()

# Exportar
dmpl_gerdau.to_csv(
    arquivo_saida,
    index=False,
    encoding="utf-8-sig"
)

print("Extração corrigida da DMPL!")
print(dmpl_gerdau.head(10).to_string(index=False))

print("\nTotal de registros:", len(dmpl_gerdau))
print("Duplicatas exatas:", dmpl_gerdau.duplicated().sum())
print("\nArquivo:", Path(arquivo_saida).resolve())
