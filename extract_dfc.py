
import pandas as pd
import zipfile
from pathlib import Path

arquivo_zip = "dfp_cia_aberta_2025.zip"
arquivo_csv = "dfp_cia_aberta_DFC_MI_con_2025.csv"
arquivo_saida = "dfc_gerdau_2025.csv"

with zipfile.ZipFile(arquivo_zip, "r") as zip_ref:
    with zip_ref.open(arquivo_csv) as arquivo:
        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="latin1"
        )

gerdau = df[
    (df["CD_CVM"].astype(str).str.zfill(6) == "003980") &
    (df["ORDEM_EXERC"] == "ÚLTIMO")
].copy()

colunas = [
    "DENOM_CIA",
    "DT_REFER",
    "CD_CONTA",
    "DS_CONTA",
    "VL_CONTA",
    "MOEDA",
    "ESCALA_MOEDA"
]

dfc_gerdau = gerdau[colunas].copy()

dfc_gerdau.to_csv(
    arquivo_saida,
    index=False,
    encoding="utf-8-sig"
)

print("Extração da DFC concluída!")
print(dfc_gerdau.head(10))
print("\nTotal de registros:", len(dfc_gerdau))
print("\nArquivo exportado:", Path(arquivo_saida).resolve())
