
import pandas as pd
import zipfile
from pathlib import Path

arquivo_zip = "dfp_cia_aberta_2024.zip"
arquivo_csv = "dfp_cia_aberta_DRE_con_2024.csv"
arquivo_saida = "dre_gerdau_2024.csv"

# Ler arquivo ZIP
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

# Selecionar colunas
colunas = [
    "DENOM_CIA",
    "DT_REFER",
    "CD_CONTA",
    "DS_CONTA",
    "VL_CONTA",
    "MOEDA",
    "ESCALA_MOEDA"
]

dre_gerdau = gerdau[colunas].copy()

# Exportar CSV
dre_gerdau.to_csv(
    arquivo_saida,
    index=False,
    encoding="utf-8-sig"
)

print("Extração da DRE 2024 concluída!")
print(dre_gerdau.head(10).to_string(index=False))
print("\nTotal de registros:", len(dre_gerdau))
print("\nArquivo:", Path(arquivo_saida).resolve())
