# Results — SQL Customer Cohort Retention & Revenue

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Sample rows loaded:** 464
- **Queries executed:** 4
- **Total rows returned:** 46
- **Queries returning data:** 4

## Interpretation

- Queries executed against the sample CSV loaded into SQLite; identical SQL logic ports to SQL Server/PostgreSQL with minor syntax changes.
- Query 'Customers and revenue by cohort' returned 4 row(s). Top row: cohort_month=2026-01; customers=25; total_revenue_aed=217137.92
- Query 'Active customers by cohort and activity month' returned 28 row(s). Top row: cohort_month=2026-01; activity_month=2026-01; active_customers=25; revenue_aed=68198.64
- Query 'Repeat customers (active in 3+ months)' returned 10 row(s). Top row: customer_id=CUST-093; cohort_month=2026-04; active_months=7; lifetime_revenue_aed=23507.55
- Query 'Revenue per customer by cohort' returned 4 row(s). Top row: cohort_month=2026-01; revenue_per_customer_aed=8685.52

Full detail: `outputs/summary.csv`.
