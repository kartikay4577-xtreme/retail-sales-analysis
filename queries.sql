-- Retail Sales Analysis
-- SQL dialect: SQLite
-- Import data/retail_sales.csv as a table named retail_sales.
-- Each row is treated as one order line / order in this simplified dataset.

-- Q1. Category performance: revenue, estimated profit and margin
SELECT
    product_category,
    COUNT(*) AS order_count,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS estimated_profit,
    ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS profit_margin_pct,
    ROUND(AVG(revenue), 2) AS average_order_value
FROM retail_sales
GROUP BY product_category
ORDER BY total_revenue DESC;


-- Q2. Monthly revenue and month-over-month growth
WITH monthly AS (
    SELECT
        strftime('%Y-%m', order_date) AS month,
        SUM(revenue) AS monthly_revenue
    FROM retail_sales
    GROUP BY strftime('%Y-%m', order_date)
),
with_previous AS (
    SELECT
        month,
        monthly_revenue,
        LAG(monthly_revenue) OVER (ORDER BY month) AS previous_month_revenue
    FROM monthly
)
SELECT
    month,
    ROUND(monthly_revenue, 2) AS monthly_revenue,
    ROUND(previous_month_revenue, 2) AS previous_month_revenue,
    ROUND(
        100.0 * (monthly_revenue - previous_month_revenue)
        / NULLIF(previous_month_revenue, 0), 2
    ) AS mom_growth_pct
FROM with_previous
ORDER BY month;


-- Q3. Regional performance and share of total revenue
SELECT
    region,
    COUNT(*) AS order_count,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(AVG(revenue), 2) AS average_order_value,
    ROUND(
        100.0 * SUM(revenue) / NULLIF((SELECT SUM(revenue) FROM retail_sales), 0),
        2
    ) AS revenue_share_pct
FROM retail_sales
GROUP BY region
ORDER BY total_revenue DESC;


-- Q4. Customer segment performance
SELECT
    customer_segment,
    COUNT(*) AS order_count,
    COUNT(DISTINCT customer_id) AS unique_customers,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS estimated_profit,
    ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS profit_margin_pct,
    ROUND(AVG(revenue), 2) AS average_order_value
FROM retail_sales
GROUP BY customer_segment
ORDER BY total_revenue DESC;


-- Q5. Compare average revenue and estimated profit by discount level.
-- This is descriptive; it does not establish that discounts caused the difference.
SELECT
    discount,
    COUNT(*) AS order_count,
    ROUND(AVG(revenue), 2) AS average_revenue,
    ROUND(AVG(profit), 2) AS average_profit,
    ROUND(SUM(profit), 2) AS total_estimated_profit
FROM retail_sales
GROUP BY discount
ORDER BY discount;


-- Q6. Top 10 customers by total revenue.
-- Segment is not grouped here because customer_id is the customer-level key.
SELECT
    customer_id,
    COUNT(*) AS order_count,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS estimated_profit,
    ROUND(AVG(revenue), 2) AS average_order_value
FROM retail_sales
GROUP BY customer_id
ORDER BY total_revenue DESC
LIMIT 10;


-- Q7. Top products by units sold (revenue is shown as a secondary measure)
SELECT
    product_category,
    product_name,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(AVG(unit_price), 2) AS average_unit_price
FROM retail_sales
GROUP BY product_category, product_name
ORDER BY units_sold DESC, total_revenue DESC
LIMIT 10;


-- Q8. Category revenue breakdown by region
SELECT
    region,
    ROUND(SUM(CASE WHEN product_category = 'Technology' THEN revenue ELSE 0 END), 2)
        AS technology_revenue,
    ROUND(SUM(CASE WHEN product_category = 'Furniture' THEN revenue ELSE 0 END), 2)
        AS furniture_revenue,
    ROUND(SUM(CASE WHEN product_category = 'Office Supplies' THEN revenue ELSE 0 END), 2)
        AS office_supplies_revenue,
    ROUND(SUM(revenue), 2) AS total_revenue
FROM retail_sales
GROUP BY region
ORDER BY total_revenue DESC;


-- Q9. Repeat-customer analysis
WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(*) AS order_count,
        SUM(revenue) AS customer_revenue
    FROM retail_sales
    GROUP BY customer_id
)
SELECT
    CASE WHEN order_count > 1 THEN 'Repeat customer'
         ELSE 'One-time customer' END AS customer_type,
    COUNT(*) AS customer_count,
    ROUND(AVG(order_count), 2) AS average_orders_per_customer,
    ROUND(AVG(customer_revenue), 2) AS average_customer_revenue
FROM customer_orders
GROUP BY customer_type
ORDER BY customer_count DESC;
