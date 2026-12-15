
import pandas as pd
import zipfile
from pathlib import Path

arquivo_zip = "dfp_cia_aberta_2025.zip"
arquivo_csv = "dfp_cia_aberta_BPA_con_2025.csv"
arquivo_saida = "bpa_gerdau_2025.csv"

# Extrair dados do ZIP
with zipfile.ZipFile(arquivo_zip, "r") as zip_ref:
    with zip_ref.open(arquivo_csv) as arquivo:
        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="latin1"
        )

# Filtrar Gerdau S.A. e exercício mais recente
gerdau = df[
    (df["CD_CVM"].astype(str).str.zfill(6) == "003980") &
    (df["ORDEM_EXERC"] == "ÚLTIMO")
].copy()

# Selecionar colunas relevantes
colunas = [
    "DENOM_CIA",
    "DT_REFER",
    "CD_CONTA",
    "DS_CONTA",
    "VL_CONTA",
    "MOEDA",
    "ESCALA_MOEDA"
]

bpa_gerdau = gerdau[colunas].copy()

# Exportar CSV
bpa_gerdau.to_csv(
    arquivo_saida,
    index=False,
    encoding="utf-8-sig"
)

print("Extração do BPA concluída!")
print(bpa_gerdau.head(10))
print("\nTotal de registros:", len(bpa_gerdau))

caminho = Path(arquivo_saida).resolve()
print("\nArquivo exportado:", caminho)
