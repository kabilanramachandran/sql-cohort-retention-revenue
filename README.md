# SQL Customer Cohort Retention & Revenue

**Cohort SQL for customer counts, repeat activity and revenue by acquisition month.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: SQL Reporting · Tools: SQL (SQLite-compatible), Python runner

> The friendly version first — full detail underneath.

![SQL Customer Cohort Retention & Revenue — dashboard summary from sample data](outputs/dashboard.png)
*A visual summary computed from synthetic sample data.*

![SQL Customer Cohort Retention & Revenue — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

### Executed query outputs (sample data)

| Query | Rows | Headline result |
|---|---:|---|
| Customers and revenue by cohort | 4 | cohort_month=2026-01; customers=25; total_revenue_aed=217137.92 |
| Active customers by cohort and activity month | 28 | cohort_month=2026-01; activity_month=2026-01; active_customers=25; revenue_aed=68198.64 |
| Repeat customers (active in 3+ months) | 10 | customer_id=CUST-093; cohort_month=2026-04; active_months=7; lifetime_revenue_aed=23507.55 |
| Revenue per customer by cohort | 4 | cohort_month=2026-01; revenue_per_customer_aed=8685.52 |

## Headline results (sample data)

| Metric | Sample value |
|---|---:|
| Sample rows loaded | 464 |
| Queries executed | 4 |
| Total rows returned | 46 |
| Queries returning data | 4 |

> **Insight:** Query 'Customers and revenue by cohort' returned 4 row(s). Top row: cohort_month=2026-01; customers=25; total_revenue_aed=217137.92

## The business problem
Total revenue growth hides whether new customers stay or churn after month one.

## How it works
1. Load the sample extract into a relational table.
2. Run named, commented queries from queries.sql.
3. Capture row counts and top rows as proof of execution.

## What this shows — hire me for
This project demonstrates SQL reporting straight from the general ledger — and subledger queries for AP/AR control. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Want this built on your data? See my services and contact options: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python sql_cohort_retention_revenue.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (464 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `sql_cohort_retention_revenue.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `queries.sql` — named, commented SQL queries
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
SQL, Financial reporting, Data extraction · SQL (SQLite-compatible), Python runner

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented in the code and must be replaced with live policy/ERP data before any real decision. Tax projects are estimators, not tax advice.

---
Related projects: [sql-gl-reporting-queries](https://github.com/kabilanramachandran/sql-gl-reporting-queries) · [sql-ap-ar-subledger-queries](https://github.com/kabilanramachandran/sql-ap-ar-subledger-queries)
