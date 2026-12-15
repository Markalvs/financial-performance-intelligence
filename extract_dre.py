
import pandas as pd
import zipfile
from pathlib import Path

# --------------------------------------------------
# 1. CONFIGURAÇÕES
# --------------------------------------------------

arquivo_zip = "dfp_cia_aberta_2025.zip"
arquivo_csv = "dfp_cia_aberta_DRE_con_2025.csv"

arquivo_saida = "dre_gerdau_2025.csv"

# --------------------------------------------------
# 2. EXTRAÇÃO DOS DADOS
# --------------------------------------------------

with zipfile.ZipFile(arquivo_zip, "r") as zip_ref:

    with zip_ref.open(arquivo_csv) as arquivo:
        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="latin1"
        )

# --------------------------------------------------
# 3. FILTRAGEM DA GERDAU
# --------------------------------------------------

gerdau = df[
    (df["CD_CVM"].astype(str).str.zfill(6) == "003980") &
    (df["ORDEM_EXERC"] == "ÚLTIMO")
].copy()

# --------------------------------------------------
# 4. SELEÇÃO DAS COLUNAS
# --------------------------------------------------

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

# --------------------------------------------------
# 5. EXIBIÇÃO DOS RESULTADOS
# --------------------------------------------------

print("\nDRE CONSOLIDADA - GERDAU S.A.\n")

print(dre_gerdau.to_string(index=False))

print("\nTotal de registros:", len(dre_gerdau))

# --------------------------------------------------
# 6. EXPORTAÇÃO PARA CSV
# --------------------------------------------------

dre_gerdau.to_csv(
    arquivo_saida,
    index=False,
    encoding="utf-8-sig"
)

# --------------------------------------------------
# 7. CONFIRMAÇÃO
# --------------------------------------------------

caminho_saida = Path(arquivo_saida).resolve()

if caminho_saida.exists():
    print("\nArquivo exportado com sucesso!")
    print("Local:", caminho_saida)
else:
    print("\nErro ao exportar o arquivo.")
