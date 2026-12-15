"""
Generates a realistic synthetic retail sales dataset and saves it to data/retail_sales.csv.
Run this once before running eda_analysis.py.
"""

import csv
import random
import os
from datetime import date, timedelta

random.seed(42)

REGIONS = ["North", "South", "East", "West"]
SEGMENTS = ["Consumer", "Corporate", "Home Office"]

PRODUCTS = {
    "Technology": {
        "Laptops":       (650, 1400),
        "Monitors":      (180,  420),
        "Keyboards":     ( 25,   90),
        "USB Hubs":      ( 15,   45),
        "Webcams":       ( 40,  120),
    },
    "Furniture": {
        "Office Chairs": (120,  480),
        "Standing Desks":(280,  750),
        "Bookshelves":   ( 60,  200),
        "Filing Cabinets":( 80, 220),
        "Desk Lamps":    ( 20,   65),
    },
    "Office Supplies": {
        "Notebooks":     (  5,   18),
        "Pens (Pack)":   (  3,   12),
        "Printer Paper": (  8,   25),
        "Staplers":      ( 10,   30),
        "Binders":       (  4,   16),
    },
}

CATEGORY_MARGINS = {
    "Technology": 0.18,
    "Furniture":  0.28,
    "Office Supplies": 0.42,
}

# Seasonal revenue multipliers per month (index 0 = Jan)
SEASONALITY = [0.75, 0.70, 0.85, 0.90, 0.95, 1.00,
               0.90, 0.95, 1.05, 1.10, 1.30, 1.55]

DISCOUNTS = [0.0, 0.0, 0.0, 0.10, 0.20]

START = date(2023, 1, 1)
END   = date(2023, 12, 31)
TOTAL_ROWS = 2000

def random_date(start, end):
    span = (end - start).days
    day_offset = random.choices(
        range(span + 1),
        weights=[SEASONALITY[(start + timedelta(d)).month - 1] for d in range(span + 1)]
    )[0]
    return start + timedelta(day_offset)

rows = []
customer_segments = {}
for i in range(1, TOTAL_ROWS + 1):
    category = random.choices(
        list(PRODUCTS.keys()), weights=[0.30, 0.25, 0.45]
    )[0]
    sub_cat  = random.choice(list(PRODUCTS[category].keys()))
    lo, hi   = PRODUCTS[category][sub_cat]
    unit_price = round(random.uniform(lo, hi), 2)
    quantity   = random.randint(1, 5)
    discount   = random.choice(DISCOUNTS)
    revenue    = round(unit_price * quantity * (1 - discount), 2)
    profit     = round(revenue * CATEGORY_MARGINS[category], 2)
    region     = random.choice(REGIONS)
    cust_id    = f"CUST-{random.randint(1000, 1199):04d}"
    if cust_id not in customer_segments:
        customer_segments[cust_id] = random.choice(SEGMENTS)
    segment = customer_segments[cust_id]
    order_date = random_date(START, END)

    rows.append({
        "order_id":        f"ORD-{i:05d}",
        "order_date":      order_date.isoformat(),
        "customer_id":     cust_id,
        "customer_segment": segment,
        "region":          region,
        "product_category": category,
        "product_name":    sub_cat,
        "quantity":        quantity,
        "unit_price":      unit_price,
        "discount":        discount,
        "revenue":         revenue,
        "profit":          profit,
    })

data_dir = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(data_dir, exist_ok=True)
out = os.path.join(data_dir, "retail_sales.csv")
with open(out, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} rows → {out}")
