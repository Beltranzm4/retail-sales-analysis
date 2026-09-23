# Retail Sales Analysis (2022-2025)

End-to-end analysis of a retail transactions dataset: data quality audit, SQL-driven
business analytics (DuckDB), customer segmentation and predictive modeling.

> **Status:** work in progress. Project scope is being defined after the initial data exploration.
> > **Status:** en progreso. El objetivo se definirá tras la exploración inical (Notebook_03)

## Dataset

[Retail Sales Dataset](https://www.kaggle.com/datasets/danielsowah123/retail-sales-dataset)
(Kaggle): ~18k transaction lines x 36 columns, covering customers, products, stores,
channels, pricing, profit, delivery and returns.

## Project structure

```
data/         raw and processed data (not versioned)
notebooks/    analysis, one notebook per phase
sql/          reusable SQL queries
src/          helper code (data download, cleaning)
reports/      exported figures
docs/         decisions log and dataset notes
```

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Roadmap

1. Data understanding and quality audit
2. Data cleaning
3. SQL business analysis
4. Customer segmentation
5. Predictive modeling
