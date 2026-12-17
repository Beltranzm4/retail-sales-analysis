# Retail Sales Analysis (2022-2025)

End-to-end analysis of a retail transactions dataset: data quality audit, cleaning
pipeline, SQL business analytics (DuckDB), customer segmentation and predictive
modeling.

> **Status:** phases 1 to 3 are complete. The modeling target proposed after the exploratory analysis,
> repurchase within 12 months, is still to be confirmed.

## Main findings

From [notebooks/03_exploratory_analysis.ipynb](notebooks/03_exploratory_analysis.ipynb):

- **Profitability:** 6.99M net revenue and 1.39M net profit in 2022-2025, a margin of about 20%.
- **Christmas:** November and December sell about 59% more transactions, but profit is about 12% below
  the average of the other months.
- **Discounts:** a transaction has about 2.1 to 2.2 units at every discount level, while the margin
  falls from 25% to 5%.
- **Products:** 6 of 28 products give half of the profit, and the two laptops alone give 30%.
- **2025:** net revenue rose 22%, from more transactions (+14%) and a higher ticket (+7%).
- **Customers:** about 37-38% of customers with one purchase come back within a year, against 75-78% of
  those with six or more.

The dataset is synthetic and several of its fields contradict each other, so these findings describe
this dataset and not a real retailer.

## Reports

Two visual reports summarise phases 1 and 2, for reading without opening a
notebook. They are written in Spanish; the notebooks, the code and the decision log are
in English.

- [Bitácora de datos](https://beltranzm4.github.io/retail-sales-analysis/reports/01-data-understanding.html) — what the audit checked, what it found, and what was decided about each problem
- [Datos en limpio](https://beltranzm4.github.io/retail-sales-analysis/reports/02-data-cleaning.html) — how those decisions were applied, one step at a time

## Dataset

[Retail Sales Dataset](https://www.kaggle.com/datasets/danielsowah123/retail-sales-dataset)
(Kaggle): 18,045 transaction lines x 36 columns, covering customers, products, stores,
channels, pricing, profit, delivery and returns. The data is not versioned in this
repository; `src/download_data.py` fetches it from Kaggle.

## What the audit found

`Order_ID` does not group the lines of an order. Of the 3,053 order IDs with more than
one line, 3,052 mix rows from different customers or different dates. That rules out
market basket analysis and any per-order metric, so the unit of analysis is the
transaction row.

112 rows carry a sales or profit figure that fails its own formula, and none of them
were deleted. Six customers appear in the dataset exactly once, and that single
appearance is one of the 112. They are flagged with `is_reliable` instead, which lets
revenue and profit calculations skip them while customer counts, product mix and
geography keep the full table.

203 of the 220 missing ages were recovered by repairing errors before filling gaps. Age
is constant per customer here, but four customers contradicted themselves, and that
conflict blocked the lookup for the whole column. Removing those four wrong values first
unblocked the rest.

Every decision taken, with its rationale, is logged in [docs/decisions.md](docs/decisions.md).

## Project structure

```
data/         raw and processed data (not versioned)
notebooks/    analysis, one notebook per phase
sql/          reusable SQL queries
src/          helper code (data download, cleaning)
reports/      published reports and exported figures
docs/         decisions log and dataset notes
```

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Then run the notebooks in order. Notebook 01 downloads the raw data on its first run;
notebook 02 writes the clean dataset to `data/processed/`.

## Roadmap

- [x] **1. Data understanding** — structure, data dictionary and full quality audit
- [x] **2. Data cleaning** — decisions applied, clean dataset written, 28 validation checks passing
- [x] **3. Exploratory analysis** — KPIs, seasonality, products, customers, channels, geography and returns
- [ ] **4. Customer segmentation** — RFM built from behaviour, not from `Customer_Segment`
- [ ] **5. Predictive modeling** — proposed target: repurchase within 12 months
