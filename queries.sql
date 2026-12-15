-- Retail Sales Analysis – SQL Queries
-- Dataset: retail_sales.csv (imported as table `retail_sales`)
-- Compatible with SQLite, PostgreSQL, MySQL

-- ─────────────────────────────────────────────────────────────
-- Q1. Total revenue, profit, and order count by product category
-- ─────────────────────────────────────────────────────────────
SELECT
    product_category,
    COUNT(*)                                          AS order_count,
    ROUND(SUM(revenue), 2)                            AS total_revenue,
    ROUND(SUM(profit), 2)                             AS total_profit,
    ROUND(SUM(profit) / SUM(revenue) * 100, 1)        AS profit_margin_pct,
    ROUND(AVG(revenue), 2)                            AS avg_order_value
FROM retail_sales
GROUP BY product_category
ORDER BY total_revenue DESC;


-- ─────────────────────────────────────────────────────────────
-- Q2. Monthly revenue trend with month-over-month growth
-- ─────────────────────────────────────────────────────────────
WITH monthly AS (
    SELECT
        strftime('%Y-%m', order_date)   AS month,          -- SQLite; use DATE_FORMAT for MySQL
        ROUND(SUM(revenue), 2)          AS monthly_revenue
    FROM retail_sales
    GROUP BY month
)
SELECT
    month,
    monthly_revenue,
    LAG(monthly_revenue) OVER (ORDER BY month)              AS prev_month_revenue,
    ROUND(
        (monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY month))
        / LAG(monthly_revenue) OVER (ORDER BY month) * 100,
    1)                                                      AS mom_growth_pct
FROM monthly
ORDER BY month;


-- ─────────────────────────────────────────────────────────────
-- Q3. Regional performance – revenue and order count
-- ─────────────────────────────────────────────────────────────
SELECT
    region,
    COUNT(*)                                AS order_count,
    ROUND(SUM(revenue), 2)                  AS total_revenue,
    ROUND(AVG(revenue), 2)                  AS avg_order_value,
    ROUND(SUM(revenue) / (
        SELECT SUM(revenue) FROM retail_sales
    ) * 100, 1)                             AS revenue_share_pct
FROM retail_sales
GROUP BY region
ORDER BY total_revenue DESC;


-- ─────────────────────────────────────────────────────────────
-- Q4. Customer segment comparison – revenue, profit, and AOV
-- ─────────────────────────────────────────────────────────────
SELECT
    customer_segment,
    COUNT(*)                                              AS order_count,
    COUNT(DISTINCT customer_id)                           AS unique_customers,
    ROUND(SUM(revenue), 2)                                AS total_revenue,
    ROUND(SUM(profit), 2)                                 AS total_profit,
    ROUND(SUM(profit) / SUM(revenue) * 100, 1)            AS profit_margin_pct,
    ROUND(SUM(revenue) / COUNT(*), 2)                     AS avg_order_value
FROM retail_sales
GROUP BY customer_segment
ORDER BY total_revenue DESC;


-- ─────────────────────────────────────────────────────────────
-- Q5. Impact of discounts on average profit
-- ─────────────────────────────────────────────────────────────
SELECT
    discount,
    COUNT(*)                           AS order_count,
    ROUND(AVG(revenue), 2)             AS avg_revenue,
    ROUND(AVG(profit), 2)              AS avg_profit,
    ROUND(SUM(profit), 2)              AS total_profit
FROM retail_sales
GROUP BY discount
ORDER BY discount;


-- ─────────────────────────────────────────────────────────────
-- Q6. Top 10 customers by total revenue
-- ─────────────────────────────────────────────────────────────
SELECT
    customer_id,
    customer_segment,
    COUNT(*)                           AS order_count,
    ROUND(SUM(revenue), 2)             AS total_revenue,
    ROUND(SUM(profit), 2)              AS total_profit,
    ROUND(AVG(revenue), 2)             AS avg_order_value
FROM retail_sales
GROUP BY customer_id, customer_segment
ORDER BY total_revenue DESC
LIMIT 10;


-- ─────────────────────────────────────────────────────────────
-- Q7. Best-selling products by quantity and revenue
-- ─────────────────────────────────────────────────────────────
SELECT
    product_category,
    product_name,
    SUM(quantity)                      AS units_sold,
    ROUND(SUM(revenue), 2)             AS total_revenue,
    ROUND(AVG(unit_price), 2)          AS avg_unit_price
FROM retail_sales
GROUP BY product_category, product_name
ORDER BY total_revenue DESC
LIMIT 10;


-- ─────────────────────────────────────────────────────────────
-- Q8. Category revenue breakdown by region (pivot-style)
-- ─────────────────────────────────────────────────────────────
SELECT
    region,
    ROUND(SUM(CASE WHEN product_category = 'Technology'     THEN revenue ELSE 0 END), 2) AS technology_revenue,
    ROUND(SUM(CASE WHEN product_category = 'Furniture'      THEN revenue ELSE 0 END), 2) AS furniture_revenue,
    ROUND(SUM(CASE WHEN product_category = 'Office Supplies'THEN revenue ELSE 0 END), 2) AS office_supplies_revenue,
    ROUND(SUM(revenue), 2)                                                                AS total_revenue
FROM retail_sales
GROUP BY region
ORDER BY total_revenue DESC;
