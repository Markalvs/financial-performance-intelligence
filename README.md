# Financial Performance Intelligence

Financial data analysis project focused on **Gerdau S.A.**, using publicly available financial statements from the Brazilian Securities and Exchange Commission (CVM).

## Objectives

- Extract financial data from CVM datasets.
- Process and transform data using Python and Pandas.
- Organize financial statements for analytical purposes.
- Prepare structured datasets for Power BI dashboards.

## Tech Stack

- **Python** — Data extraction and processing.
- **Pandas** — Data manipulation and transformation.
- **Excel** — Structured data storage.
- **Power BI** — Data visualization and analysis.
- **Git & GitHub** — Version control.

## Data Sources

Financial statements obtained from the official CVM database:

- Income Statement (DRE)
- Balance Sheet – Assets (BPA)
- Balance Sheet – Liabilities and Equity (BPP)
- Cash Flow Statement (DFC)
- Statement of Changes in Equity (DMPL)
- Value Added Statement (DVA)

**Company:** Gerdau S.A.  
**Reporting year:** 2025

## Data Pipeline

1. Extract financial statements from CVM datasets.
2. Filter records by company registration code.
3. Clean and standardize data using Pandas.
4. Convert financial values from thousands to millions of BRL.
5. Export processed datasets to CSV and Excel.
6. Prepare data for Power BI analysis.

## Project Structure

```text
financial-performance-intelligence/
│
├── extract_*.py
├── transform_*.py
├── clean_dre.py
├── export_excel.py
│
├── *_gerdau_2025.csv
├── *_gerdau_2025_tratado.csv
│
├── gerdau_financial_data_2025.xlsx
└── README.md
```

## Project Status

**Current stage:** Data extraction, transformation and consolidation completed for the 2025 financial statements.

**Next steps:** Historical data integration (2021–2025), data modeling and Power BI dashboard development.

## Author

[Mark Alves](https://github.com/Markalvs)