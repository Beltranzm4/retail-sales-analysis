# Retail Sales Analysis (2022-2025)

End-to-end analysis of a retail transactions dataset: data quality audit, cleaning
pipeline, SQL business analytics (DuckDB), customer segmentation and predictive
modeling.

> **Status:** phases 1 and 2 are complete. The modeling target will be decided after the
> exploratory analysis in notebook 03, once the data has shown what is worth predicting.

## Reports

Two visual reports summarise the work done so far, for reading without opening a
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
- [x] **2. Data cleaning** — decisions applied, clean dataset written, 27 validation checks passing
- [ ] **3. Exploratory analysis** — revenue, margin and returns by product, store and region
- [ ] **4. Customer segmentation** — RFM on transaction frequency and value
- [ ] **5. Predictive modeling** — target chosen once the analysis justifies one
