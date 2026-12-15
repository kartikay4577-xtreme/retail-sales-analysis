# Retail Sales Analysis – Exploratory Data Analysis

An end-to-end data analytics project covering data generation, cleaning, SQL-based querying,
Python EDA, and chart-based reporting on a 2,000-row synthetic retail sales dataset.

## Tools & Technologies
Python (Pandas, Matplotlib, Seaborn) · SQL · Excel-compatible CSV

## Project Structure

```
retail-sales-analysis/
├── data/
│   └── retail_sales.csv       # Generated dataset (2,000 rows, 12 columns)
├── charts/                    # Output charts (PNG)
├── generate_data.py           # Synthetic data generator
├── eda_analysis.py            # Full EDA: cleaning, analysis, charts
├── queries.sql                # 8 analytical SQL queries
└── requirements.txt
```

## Dataset

| Column | Description |
|---|---|
| order_id | Unique order identifier |
| order_date | Date of purchase (2023-01-01 – 2023-12-31) |
| customer_id | Customer reference |
| customer_segment | Consumer / Corporate / Home Office |
| region | North / South / East / West |
| product_category | Technology / Furniture / Office Supplies |
| product_name | Product sub-category name |
| quantity | Units ordered (1–5) |
| unit_price | Price per unit (USD) |
| discount | Discount applied (0%, 10%, 20%) |
| revenue | Net revenue after discount |
| profit | Profit based on category margin |

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Generate the dataset
python generate_data.py

# 3. Run the EDA (saves 5 charts to charts/)
python eda_analysis.py
```

The SQL queries in `queries.sql` can be run against the CSV imported into any SQL tool
(DB Browser for SQLite, DBeaver, or directly in PostgreSQL/MySQL).

## Key Findings

- **Technology** is the highest-revenue category, contributing **59.5%** of total annual revenue ($508K of $854K).
- **December** was the peak sales month ($106K) — **195% higher** than January ($36K), revealing strong year-end seasonality.
- **South** region led all four regions in total revenue; **East** was the lowest performer.
- **Corporate** segment generated the most revenue ($302K); all three segments had similar profit margins (~22–23%).
- Applying a **20% discount reduces average profit by 29%** per order ($106 → $75), with no significant uplift in order volume to compensate.

## Charts

| Chart | Business Question |
|---|---|
| `1_monthly_revenue_trend.png` | How did sales change across the year? |
| `2_revenue_by_category.png` | Which category drives the most revenue? |
| `3_revenue_by_region.png` | Which regions are top / bottom performers? |
| `4_segment_revenue_profit.png` | Which customer segment generates the most value? |
| `5_discount_impact_on_profit.png` | Do discounts hurt margins? |
