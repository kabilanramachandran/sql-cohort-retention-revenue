# SQL Customer Cohort Retention & Revenue

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** SQL Reporting · **Tools:** SQL (SQLite-compatible), Python runner

## Problem
Total revenue growth hides whether new customers stay or churn after month one.

## What this project does
Cohort SQL for customer counts, repeat activity and revenue by acquisition month.

## Method
1. Load the sample extract into a relational table.
2. Run named, commented queries from queries.sql.
3. Capture row counts and top rows as proof of execution.

## How to run
```bash
pip install -r requirements.txt
python sql_cohort_retention_revenue.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (464 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `sql_cohort_retention_revenue.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `queries.sql` — named, commented SQL queries

## Skills shown
SQL, Financial reporting, Data extraction · SQL (SQLite-compatible), Python runner

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Sample rows loaded: 464
- Queries executed: 4
- Total rows returned: 46
- Queries returning data: 4

Full results: `outputs/results.md`.
