-- SQL Customer Cohort Retention & Revenue (SAMPLE data, SQLite-compatible SQL)
-- Table: data (loaded from data/sample_data.csv)

-- @query: Customers and revenue by cohort
SELECT cohort_month, COUNT(DISTINCT customer_id) AS customers,
       ROUND(SUM(revenue_aed),2) AS total_revenue_aed
FROM data GROUP BY cohort_month ORDER BY cohort_month;

-- @query: Active customers by cohort and activity month
SELECT cohort_month, activity_month, COUNT(DISTINCT customer_id) AS active_customers,
       ROUND(SUM(revenue_aed),2) AS revenue_aed
FROM data
GROUP BY cohort_month, activity_month ORDER BY cohort_month, activity_month;

-- @query: Repeat customers (active in 3+ months)
SELECT customer_id, cohort_month, COUNT(DISTINCT activity_month) AS active_months,
       ROUND(SUM(revenue_aed),2) AS lifetime_revenue_aed
FROM data
GROUP BY customer_id, cohort_month HAVING active_months >= 3 ORDER BY lifetime_revenue_aed DESC LIMIT 10;

-- @query: Revenue per customer by cohort
SELECT cohort_month, ROUND(SUM(revenue_aed)/COUNT(DISTINCT customer_id),2) AS revenue_per_customer_aed
FROM data GROUP BY cohort_month ORDER BY cohort_month;

