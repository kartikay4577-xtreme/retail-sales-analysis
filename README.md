# Retail Sales Analysis

An end-to-end data analysis project built to explore retail sales performance using Python, Pandas and SQL. The project focuses on answering practical business questions related to revenue, product categories, customer segments, regional performance and discounts.

I used a synthetic retail dataset to practise data validation, exploratory data analysis, SQL querying and data visualization. The results demonstrate an analysis workflow and should not be interpreted as findings about a real retailer.

## Project at a Glance

- **Dataset:** 2,000 order-line records covering January–December 2023
- **Tools:** Python, Pandas, SQLite, Matplotlib and Seaborn
- **Testing:** Pytest
- **Main work:** Data validation, exploratory analysis, business-focused SQL queries and visual reporting

## Business Questions

This project explores nine business questions:

1. Which product categories contribute the most revenue and estimated profit?
2. How does revenue change month by month?
3. Which regions generate the highest revenue and average order value?
4. How do customer segments compare in terms of revenue, profit and order count?
5. How do average revenue and estimated profit vary by discount level?
6. Which customers contribute the most revenue?
7. Which products sell the most units?
8. How does product category revenue vary across regions?
9. How many customers placed more than one order?

These questions are descriptive. For example, differences in average profit across discount groups do not establish that discounts caused those differences.

## Repository Structure

```text
retail-sales-analysis/
│
├── data/
│   └── retail_sales.csv
│
├── charts/
│   ├── 1_monthly_revenue_trend.png
│   ├── 2_revenue_by_category.png
│   ├── 3_revenue_by_region.png
│   ├── 4_segment_revenue_profit.png
│   └── 5_discount_impact_on_profit.png
│
├── tests/
│   └── test_data_quality.py
│
├── data_quality.py
├── generate_data.py
├── eda_analysis.py
├── queries.sql
├── requirements.txt
└── README.md
```

## Dataset Description

The dataset contains 12 columns:

| Column | Description |
|---|---|
| order_id | Unique order identifier |
| order_date | Date of the order |
| customer_id | Customer identifier |
| customer_segment | Consumer, Corporate or Home Office |
| region | North, South, East or West |
| product_category | Technology, Furniture or Office Supplies |
| product_name | Product name |
| quantity | Number of units |
| unit_price | Price per unit before discount |
| discount | Discount rate |
| revenue | Revenue after discount |
| profit | Estimated profit based on category-level margins |

## Data Quality and Validation

The project includes a separate `data_quality.py` module to validate the dataset before analysis.

The validation checks include:

- Required columns are present.
- Missing values are checked.
- Duplicate order IDs are rejected.
- Dates are converted to datetime format.
- Quantities and unit prices must be positive.
- Discount values must be valid.
- Revenue calculations are checked against the source fields.

Invalid data raises an error rather than silently continuing with potentially misleading results.

Automated tests are included in `tests/test_data_quality.py`.

## Exploratory Data Analysis

The `eda_analysis.py` script uses Pandas to calculate business metrics and generate five visualizations.

The analysis includes:

- Total revenue, average order value and median order value.
- Monthly revenue and month-over-month growth.
- Revenue contribution by product category.
- Regional revenue comparison.
- Customer segment performance.
- Average estimated profit by discount level.

The script generates the charts inside the `charts/` directory.

## Visualizations

### 1. Monthly Revenue Trend

![Monthly Revenue Trend](charts/1_monthly_revenue_trend.png)

Shows monthly revenue movement throughout 2023 and highlights month-over-month changes.

### 2. Revenue by Product Category

![Revenue by Product Category](charts/2_revenue_by_category.png)

Compares revenue contribution across Technology, Furniture and Office Supplies.

### 3. Revenue by Region

![Revenue by Region](charts/3_revenue_by_region.png)

Compares revenue generated across the four regions.

### 4. Revenue vs Estimated Profit by Customer Segment

![Revenue vs Estimated Profit by Customer Segment](charts/4_segment_revenue_profit.png)

Compares revenue and estimated profit across Consumer, Corporate and Home Office segments.

### 5. Average Estimated Profit by Discount Level

![Average Estimated Profit by Discount Level](charts/5_discount_impact_on_profit.png)

Compares average estimated profit across orders with different discount levels.

## SQL Analysis

The `queries.sql` file contains nine SQLite queries covering:

- Category performance and profit margins.
- Monthly revenue and month-over-month growth using `LAG()`.
- Regional revenue and revenue contribution.
- Customer segment analysis.
- Discount-level comparisons.
- Top 10 customers by revenue.
- Top products by units sold.
- Category revenue breakdown by region.
- Repeat-customer analysis.

SQL concepts used include:

- `SELECT`, `WHERE` and `ORDER BY`
- `GROUP BY` and aggregate functions
- `COUNT(DISTINCT)`
- Subqueries
- `CASE WHEN`
- Common Table Expressions (CTEs)
- Window functions such as `LAG()`

The SQL file is written for SQLite. Some date functions and expressions may require changes for MySQL or PostgreSQL.

## Key Findings

Based on the generated dataset:

- **Technology** contributed approximately 59.5% of total revenue.
- **South** recorded the highest regional revenue.
- **December** had the highest monthly revenue, while January had the lowest.
- **Corporate** customers contributed the highest total revenue among the three customer segments.
- Average estimated profit was lower in the 20% discount group than in the group receiving no discount.

These findings describe the synthetic dataset only and should not be interpreted as actual retail-market trends.

## Assumptions and Limitations

- The dataset is generated using `generate_data.py`; it does not contain real company or customer data.
- Profit is estimated using predefined category-level margins rather than actual product costs.
- Monthly seasonality is deliberately incorporated into the data generator.
- Customer segments are assigned consistently to customer IDs by the generator.
- Each row represents one order line. For simplicity, the project treats each row as one order in its order-count calculations.
- Currency values are illustrative USD amounts.
- The dataset contains repeat customers only, so it cannot provide a meaningful comparison between repeat and one-time customers.

Documenting these limitations is important because analysis should distinguish what the data demonstrates from what it cannot establish.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/kartikay4577-xtreme/retail-sales-analysis.git

cd retail-sales-analysis
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

Install pytest if it is not already included in the project dependencies:

```bash
python -m pip install pytest
```

### 4. Generate the dataset

```bash
python generate_data.py
```

### 5. Run exploratory data analysis

```bash
python eda_analysis.py
```

The script prints summary statistics and saves five charts in the `charts/` directory.

### 6. Run automated tests

```bash
python -m pytest -v
```

### 7. Run SQL analysis

Create a SQLite database:

```bash
sqlite3 retail_sales.db
```

Create the table:

```sql
CREATE TABLE retail_sales (
    order_id TEXT PRIMARY KEY,
    order_date TEXT,
    customer_id TEXT,
    customer_segment TEXT,
    region TEXT,
    product_category TEXT,
    product_name TEXT,
    quantity INTEGER,
    unit_price REAL,
    discount REAL,
    revenue REAL,
    profit REAL
);
```

Import the CSV:

```sql
.mode csv
.import --skip 1 data/retail_sales.csv retail_sales
```

Verify the imported records:

```sql
SELECT COUNT(*) FROM retail_sales;
```

Expected result:

```text
2000
```

Exit SQLite:

```sql
.quit
```

Execute all SQL queries:

```bash
sqlite3 -header -column retail_sales.db < queries.sql
```

## What I Learned

Through this project, I gained practical experience in:

- Validating datasets before performing analysis.
- Using Pandas for grouping, aggregation and exploratory analysis.
- Writing SQL queries to answer business questions.
- Using CTEs and window functions for analytical queries.
- Creating visualizations to communicate data findings.
- Writing automated tests for data validation.
- Documenting assumptions and limitations in an analysis project.

## Author

**Kartikay Yadav**

- GitHub: https://github.com/kartikay4577-xtreme
- Project: https://github.com/kartikay4577-xtreme/retail-sales-analysis
