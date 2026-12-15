"""
Retail Sales – Exploratory Data Analysis
-----------------------------------------
Loads and validates data/retail_sales.csv, explores key business questions,
and saves chart PNGs to the charts/ directory.

Run after generate_data.py:
    python generate_data.py
    python eda_analysis.py
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from data_quality import validate_and_clean

# ── paths ────────────────────────────────────────────────────────────────────
BASE   = os.path.dirname(os.path.abspath(__file__))
DATA   = os.path.join(BASE, "data", "retail_sales.csv")
CHARTS = os.path.join(BASE, "charts")
os.makedirs(CHARTS, exist_ok=True)

# ── consistent style ─────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
TITLE_FONT = {"fontsize": 13, "fontweight": "bold", "pad": 10}
FIG_SIZE   = (9, 5)


# ═══════════════════════════════════════════════════════════════════════════
# 1. LOAD & VALIDATE
# ═══════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("RETAIL SALES — EXPLORATORY DATA ANALYSIS")
print("=" * 60)

df = pd.read_csv(DATA)
df = validate_and_clean(df)

print(f"\n[1] Dataset shape : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"    Date range    : {df['order_date'].min().date()}  →  {df['order_date'].max().date()}")
print(f"    Null values   : {df.isnull().sum().sum()}")
print(f"    Duplicates    : {df.duplicated().sum()}")

# derived columns
df["month"]      = df["order_date"].dt.to_period("M")
df["month_name"] = df["order_date"].dt.strftime("%b")
df["month_num"]  = df["order_date"].dt.month


# ═══════════════════════════════════════════════════════════════════════════
# 2. DESCRIPTIVE STATISTICS
# ═══════════════════════════════════════════════════════════════════════════
print("\n[2] Revenue summary (USD)")
rev = df["revenue"].describe()
print(f"    Total revenue : ${df['revenue'].sum():>12,.2f}")
print(f"    Mean order    : ${rev['mean']:>12,.2f}")
print(f"    Median order  : ${df['revenue'].median():>12,.2f}")
print(f"    Max order     : ${rev['max']:>12,.2f}")
print(f"    Min order     : ${rev['min']:>12,.2f}")


# ═══════════════════════════════════════════════════════════════════════════
# 3. MONTHLY REVENUE TREND  (Q: How did sales change across the year?)
# ═══════════════════════════════════════════════════════════════════════════
monthly = (
    df.groupby("month_num")["revenue"]
    .sum()
    .reset_index()
    .rename(columns={"revenue": "total_revenue"})
)
monthly["month_abbr"] = pd.to_datetime(monthly["month_num"], format="%m").dt.strftime("%b")

# month-over-month growth
monthly["mom_pct"] = monthly["total_revenue"].pct_change() * 100

print("\n[3] Month-over-Month Revenue Growth")
for _, r in monthly.iterrows():
    mom = f"{r['mom_pct']:+.1f}%" if pd.notna(r["mom_pct"]) else "  —"
    print(f"    {r['month_abbr']:>3}  ${r['total_revenue']:>9,.0f}  ({mom})")

fig, ax = plt.subplots(figsize=FIG_SIZE)
ax.plot(monthly["month_abbr"], monthly["total_revenue"] / 1000,
        marker="o", linewidth=2.2, color="#2E86AB")
ax.fill_between(monthly["month_abbr"], monthly["total_revenue"] / 1000,
                alpha=0.12, color="#2E86AB")
ax.set_title("Monthly Revenue Trend (2023)", **TITLE_FONT)
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (USD thousands)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}k"))
plt.tight_layout()
fig.savefig(os.path.join(CHARTS, "1_monthly_revenue_trend.png"), dpi=150)
plt.close()
print("    → Saved: charts/1_monthly_revenue_trend.png")


# ═══════════════════════════════════════════════════════════════════════════
# 4. REVENUE BY PRODUCT CATEGORY  (Q: Which category drives the most revenue?)
# ═══════════════════════════════════════════════════════════════════════════
cat_rev = (
    df.groupby("product_category")["revenue"]
    .agg(total_revenue="sum", order_count="count", avg_order="mean")
    .sort_values("total_revenue", ascending=False)
    .reset_index()
)
cat_rev["revenue_share_%"] = (cat_rev["total_revenue"] / cat_rev["total_revenue"].sum() * 100).round(1)

print("\n[4] Revenue by Product Category")
for _, r in cat_rev.iterrows():
    print(f"    {r['product_category']:<18} ${r['total_revenue']:>10,.0f}  "
          f"({r['revenue_share_%']}%)  avg order ${r['avg_order']:.0f}")

colors = ["#2E86AB", "#A23B72", "#F18F01"]
fig, ax = plt.subplots(figsize=FIG_SIZE)
bars = ax.bar(cat_rev["product_category"], cat_rev["total_revenue"] / 1000,
              color=colors, edgecolor="white", linewidth=0.8)
for bar, share in zip(bars, cat_rev["revenue_share_%"]):
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1, f"{share}%",
            ha="center", va="bottom", fontsize=10, fontweight="bold")
ax.set_title("Revenue by Product Category (2023)", **TITLE_FONT)
ax.set_ylabel("Revenue (USD thousands)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}k"))
plt.tight_layout()
fig.savefig(os.path.join(CHARTS, "2_revenue_by_category.png"), dpi=150)
plt.close()
print("    → Saved: charts/2_revenue_by_category.png")


# ═══════════════════════════════════════════════════════════════════════════
# 5. REGIONAL PERFORMANCE  (Q: Which regions are top / bottom performers?)
# ═══════════════════════════════════════════════════════════════════════════
region_rev = (
    df.groupby("region")["revenue"]
    .agg(total_revenue="sum", order_count="count")
    .sort_values("total_revenue", ascending=True)
    .reset_index()
)

print("\n[5] Revenue by Region")
for _, r in region_rev.iterrows():
    print(f"    {r['region']:<8} ${r['total_revenue']:>10,.0f}  ({r['order_count']:>4} orders)")

fig, ax = plt.subplots(figsize=FIG_SIZE)
ax.barh(region_rev["region"], region_rev["total_revenue"] / 1000,
        color="#2E86AB", edgecolor="white")
ax.set_title("Revenue by Region (2023)", **TITLE_FONT)
ax.set_xlabel("Revenue (USD thousands)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}k"))
plt.tight_layout()
fig.savefig(os.path.join(CHARTS, "3_revenue_by_region.png"), dpi=150)
plt.close()
print("    → Saved: charts/3_revenue_by_region.png")


# ═══════════════════════════════════════════════════════════════════════════
# 6. CUSTOMER SEGMENT ANALYSIS  (Q: Which segment generates the most value?)
# ═══════════════════════════════════════════════════════════════════════════
seg = (
    df.groupby("customer_segment")
    .agg(total_revenue=("revenue", "sum"),
         total_profit=("profit", "sum"),
         order_count=("order_id", "count"))
    .reset_index()
)
seg["profit_margin_%"] = (seg["total_profit"] / seg["total_revenue"] * 100).round(1)
seg["avg_order_value"] = (seg["total_revenue"] / seg["order_count"]).round(2)

print("\n[6] Customer Segment Performance")
for _, r in seg.iterrows():
    print(f"    {r['customer_segment']:<14} revenue ${r['total_revenue']:>9,.0f}  "
          f"margin {r['profit_margin_%']}%  AOV ${r['avg_order_value']:.0f}")

x = range(len(seg))
w = 0.35
fig, ax = plt.subplots(figsize=FIG_SIZE)
b1 = ax.bar([i - w/2 for i in x], seg["total_revenue"] / 1000, w,
            label="Revenue", color="#2E86AB")
b2 = ax.bar([i + w/2 for i in x], seg["total_profit"] / 1000, w,
            label="Profit",  color="#A23B72")
ax.set_xticks(list(x))
ax.set_xticklabels(seg["customer_segment"])
ax.set_title("Revenue vs Profit by Customer Segment (2023)", **TITLE_FONT)
ax.set_ylabel("USD thousands")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}k"))
ax.legend()
plt.tight_layout()
fig.savefig(os.path.join(CHARTS, "4_segment_revenue_profit.png"), dpi=150)
plt.close()
print("    → Saved: charts/4_segment_revenue_profit.png")


# ═══════════════════════════════════════════════════════════════════════════
# 7. DISCOUNT IMPACT ON PROFIT  (Q: Do discounts hurt margins?)
# ═══════════════════════════════════════════════════════════════════════════
disc = (
    df.groupby("discount")
    .agg(avg_profit=("profit", "mean"), order_count=("order_id", "count"))
    .reset_index()
)
disc["discount_label"] = disc["discount"].apply(lambda d: f"{int(d*100)}%")

print("\n[7] Average Profit by Discount Level")
for _, r in disc.iterrows():
    print(f"    Discount {r['discount_label']:>4}  avg profit ${r['avg_profit']:>7.2f}  "
          f"({r['order_count']} orders)")

fig, ax = plt.subplots(figsize=FIG_SIZE)
ax.bar(disc["discount_label"], disc["avg_profit"],
       color=["#2E86AB", "#F18F01", "#C94040"], edgecolor="white")
ax.set_title("Average Profit per Order by Discount Level", **TITLE_FONT)
ax.set_xlabel("Discount Applied")
ax.set_ylabel("Average Profit (USD)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}"))
plt.tight_layout()
fig.savefig(os.path.join(CHARTS, "5_discount_impact_on_profit.png"), dpi=150)
plt.close()
print("    → Saved: charts/5_discount_impact_on_profit.png")


# ═══════════════════════════════════════════════════════════════════════════
# 8. KEY FINDINGS SUMMARY
# ═══════════════════════════════════════════════════════════════════════════
top_cat    = cat_rev.iloc[0]
top_region = region_rev.sort_values("total_revenue", ascending=False).iloc[0]
bot_region = region_rev.iloc[0]
peak_month = monthly.loc[monthly["total_revenue"].idxmax()]
low_month  = monthly.loc[monthly["total_revenue"].idxmin()]
disc_0     = disc.loc[disc["discount"] == 0.0, "avg_profit"].values[0]
disc_20    = disc.loc[disc["discount"] == 0.2, "avg_profit"].values[0]
top_seg    = seg.sort_values("total_revenue", ascending=False).iloc[0]

print("\n" + "=" * 60)
print("KEY FINDINGS")
print("=" * 60)
print(f"  • {top_cat['product_category']} is the top-revenue category "
      f"({top_cat['revenue_share_%']}% of total revenue).")
print(f"  • {top_region['region']} region leads in revenue; "
      f"{bot_region['region']} is the lowest-performing region.")
print(f"  • Peak sales month: {peak_month['month_abbr']} "
      f"(${peak_month['total_revenue']:,.0f}); "
      f"slowest: {low_month['month_abbr']} "
      f"(${low_month['total_revenue']:,.0f}) — "
      f"a {(peak_month['total_revenue']/low_month['total_revenue']-1)*100:.0f}% seasonal swing.")
print(f"  • A 20% discount cuts average profit from "
      f"${disc_0:.0f} to ${disc_20:.0f} per order "
      f"({(1 - disc_20/disc_0)*100:.0f}% reduction).")
print(f"  • {top_seg['customer_segment']} segment contributes the most revenue "
      f"(${top_seg['total_revenue']:,.0f}).")
print("=" * 60)
print(f"\nAll charts saved to: {CHARTS}\n")
