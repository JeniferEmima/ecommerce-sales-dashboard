"""
analysis.py
-----------
Full exploratory data analysis for the E-Commerce Sales dataset.
Outputs:
  - Console summary (KPIs, findings)
  - charts/ folder with 8 publication-ready charts

Run: python scripts/analysis.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
import os

warnings.filterwarnings("ignore")
os.makedirs("charts", exist_ok=True)

# ─────────────────────────────────────────────
# STYLE
# ─────────────────────────────────────────────
PALETTE = ["#1F4E79", "#2E75B6", "#9DC3E6", "#F4A261", "#E76F51", "#2A9D8F"]
sns.set_theme(style="whitegrid", palette=PALETTE)
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "figure.dpi": 150,
})

# ─────────────────────────────────────────────
# LOAD & CLEAN
# ─────────────────────────────────────────────
print("=" * 60)
print("  E-COMMERCE SALES ANALYSIS")
print("=" * 60)

df = pd.read_csv("data/ecommerce_sales.csv", parse_dates=["order_date", "ship_date"])

print(f"\n📦 Dataset shape : {df.shape}")
print(f"📅 Date range    : {df['order_date'].min().date()} → {df['order_date'].max().date()}")
print(f"🔍 Missing values:\n{df.isnull().sum()[df.isnull().sum() > 0].to_string()}")
print(f"\n📊 Data types:\n{df.dtypes.to_string()}")

# ─────────────────────────────────────────────
# KPI SUMMARY
# ─────────────────────────────────────────────
total_revenue = df["revenue"].sum()
total_profit  = df["profit"].sum()
total_orders  = len(df)
avg_order_val = df["revenue"].mean()
return_rate   = df["returned"].mean() * 100
profit_margin = (total_profit / total_revenue) * 100

print("\n" + "─" * 60)
print("  KEY PERFORMANCE INDICATORS")
print("─" * 60)
print(f"  Total Revenue     : ₹{total_revenue:>15,.2f}")
print(f"  Total Profit      : ₹{total_profit:>15,.2f}")
print(f"  Profit Margin     : {profit_margin:>14.1f}%")
print(f"  Total Orders      : {total_orders:>15,}")
print(f"  Avg Order Value   : ₹{avg_order_val:>15,.2f}")
print(f"  Return Rate       : {return_rate:>14.1f}%")
print("─" * 60)

# ─────────────────────────────────────────────
# CHART 1 — Monthly Revenue Trend (2022 vs 2023)
# ─────────────────────────────────────────────
monthly = (
    df.groupby(["year", "month"])["revenue"]
    .sum()
    .reset_index()
    .sort_values(["year", "month"])
)
month_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

fig, ax = plt.subplots(figsize=(12, 5))
for year, color in zip([2022, 2023], ["#2E75B6", "#F4A261"]):
    subset = monthly[monthly["year"] == year]
    ax.plot(subset["month"], subset["revenue"] / 1e6,
            marker="o", linewidth=2.5, markersize=6, label=str(year), color=color)

ax.set_xticks(range(1, 13))
ax.set_xticklabels(month_labels)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.1f}M"))
ax.set_title("Monthly Revenue Trend — 2022 vs 2023")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (₹ Millions)")
ax.legend(title="Year")
ax.grid(axis="y", alpha=0.4)
plt.tight_layout()
plt.savefig("charts/01_monthly_revenue_trend.png")
plt.close()
print("\n✅ Chart 1 saved: Monthly Revenue Trend")

# ─────────────────────────────────────────────
# CHART 2 — Revenue by Category (Bar)
# ─────────────────────────────────────────────
cat_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(cat_revenue.index, cat_revenue.values / 1e6, color=PALETTE)
for bar, val in zip(bars, cat_revenue.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
            f"₹{val/1e6:.1f}M", ha="center", va="bottom", fontsize=10, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
ax.set_title("Total Revenue by Product Category")
ax.set_xlabel("Category")
ax.set_ylabel("Revenue (₹ Millions)")
plt.tight_layout()
plt.savefig("charts/02_revenue_by_category.png")
plt.close()
print("✅ Chart 2 saved: Revenue by Category")

# ─────────────────────────────────────────────
# CHART 3 — Profit Margin by Category
# ─────────────────────────────────────────────
cat_margin = (
    df.groupby("category")[["profit", "revenue"]].sum()
    .assign(margin=lambda x: (x["profit"] / x["revenue"]) * 100)
    .sort_values("margin", ascending=False)
)

fig, ax = plt.subplots(figsize=(10, 5))
colors = ["#2A9D8F" if m > cat_margin["margin"].mean() else "#E76F51"
          for m in cat_margin["margin"]]
bars = ax.bar(cat_margin.index, cat_margin["margin"], color=colors)
ax.axhline(cat_margin["margin"].mean(), color="#1F4E79", linestyle="--",
           linewidth=1.5, label=f"Avg: {cat_margin['margin'].mean():.1f}%")
for bar, val in zip(bars, cat_margin["margin"]):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.2,
            f"{val:.1f}%", ha="center", va="bottom", fontsize=10)
ax.set_title("Profit Margin by Category")
ax.set_ylabel("Profit Margin (%)")
ax.legend()
plt.tight_layout()
plt.savefig("charts/03_profit_margin_by_category.png")
plt.close()
print("✅ Chart 3 saved: Profit Margin by Category")

# ─────────────────────────────────────────────
# CHART 4 — Regional Revenue (Pie)
# ─────────────────────────────────────────────
region_rev = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(
    region_rev.values, labels=region_rev.index,
    autopct="%1.1f%%", colors=PALETTE[:4],
    startangle=140, pctdistance=0.8,
    wedgeprops={"edgecolor": "white", "linewidth": 2}
)
for t in autotexts:
    t.set_fontsize(12)
    t.set_fontweight("bold")
ax.set_title("Revenue Share by Region", pad=20)
plt.tight_layout()
plt.savefig("charts/04_regional_revenue_pie.png")
plt.close()
print("✅ Chart 4 saved: Regional Revenue Pie")

# ─────────────────────────────────────────────
# CHART 5 — Quarterly Revenue Comparison
# ─────────────────────────────────────────────
quarterly = df.groupby(["year", "quarter"])["revenue"].sum().unstack(level=0)

fig, ax = plt.subplots(figsize=(9, 5))
x = np.arange(4)
w = 0.35
bars1 = ax.bar(x - w/2, quarterly[2022].values / 1e6, w, label="2022", color="#2E75B6")
bars2 = ax.bar(x + w/2, quarterly[2023].values / 1e6, w, label="2023", color="#F4A261")
for bars in [bars1, bars2]:
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1,
                f"₹{bar.get_height():.1f}M", ha="center", va="bottom", fontsize=9)
ax.set_xticks(x)
ax.set_xticklabels(["Q1", "Q2", "Q3", "Q4"])
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
ax.set_title("Quarterly Revenue Comparison — 2022 vs 2023")
ax.set_ylabel("Revenue (₹ Millions)")
ax.legend()
plt.tight_layout()
plt.savefig("charts/05_quarterly_comparison.png")
plt.close()
print("✅ Chart 5 saved: Quarterly Comparison")

# ─────────────────────────────────────────────
# CHART 6 — Top 10 Subcategories by Revenue
# ─────────────────────────────────────────────
top_sub = df.groupby("subcategory")["revenue"].sum().nlargest(10).sort_values()

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(top_sub.index, top_sub.values / 1e6, color="#2E75B6")
for bar, val in zip(bars, top_sub.values):
    ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height() / 2,
            f"₹{val/1e6:.1f}M", va="center", fontsize=10)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
ax.set_title("Top 10 Subcategories by Revenue")
ax.set_xlabel("Revenue (₹ Millions)")
plt.tight_layout()
plt.savefig("charts/06_top10_subcategories.png")
plt.close()
print("✅ Chart 6 saved: Top 10 Subcategories")

# ─────────────────────────────────────────────
# CHART 7 — Sales Channel & Payment Method
# ─────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

ch_rev = df.groupby("channel")["revenue"].sum().sort_values(ascending=False)
axes[0].bar(ch_rev.index, ch_rev.values / 1e6, color=PALETTE[:3])
for i, (ch, val) in enumerate(zip(ch_rev.index, ch_rev.values)):
    axes[0].text(i, val / 1e6 + 0.2, f"₹{val/1e6:.1f}M", ha="center", fontsize=11, fontweight="bold")
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
axes[0].set_title("Revenue by Sales Channel")
axes[0].set_ylabel("Revenue (₹ Millions)")

pm_count = df["payment_method"].value_counts()
axes[1].pie(pm_count.values, labels=pm_count.index, autopct="%1.1f%%",
            colors=PALETTE, startangle=90,
            wedgeprops={"edgecolor": "white", "linewidth": 1.5})
axes[1].set_title("Orders by Payment Method")

plt.tight_layout()
plt.savefig("charts/07_channel_and_payment.png")
plt.close()
print("✅ Chart 7 saved: Channel & Payment")

# ─────────────────────────────────────────────
# CHART 8 — Revenue vs Discount Scatter + Return Rate Heatmap
# ─────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

sample = df.sample(500, random_state=42)
scatter = axes[0].scatter(
    sample["discount_pct"], sample["revenue"],
    c=sample["profit"], cmap="RdYlGn", alpha=0.6, s=40
)
plt.colorbar(scatter, ax=axes[0], label="Profit (₹)")
axes[0].set_xlabel("Discount %")
axes[0].set_ylabel("Revenue (₹)")
axes[0].set_title("Discount % vs Revenue\n(color = Profit)")
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))

pivot_return = df.pivot_table(
    values="returned", index="category", columns="quarter",
    aggfunc="mean"
) * 100
sns.heatmap(
    pivot_return, ax=axes[1], annot=True, fmt=".1f",
    cmap="YlOrRd", linewidths=0.5, cbar_kws={"label": "Return Rate (%)"}
)
axes[1].set_title("Return Rate (%) by Category & Quarter")
axes[1].set_xlabel("")

plt.tight_layout()
plt.savefig("charts/08_discount_and_returns.png")
plt.close()
print("✅ Chart 8 saved: Discount & Returns Heatmap")

# ─────────────────────────────────────────────
# FINDINGS SUMMARY
# ─────────────────────────────────────────────
best_cat   = cat_revenue.idxmax()
worst_cat  = cat_revenue.idxmin()
best_q_df  = df.groupby(["year","quarter"])["revenue"].sum()
best_period = best_q_df.idxmax()
q3_2022    = df[(df["year"]==2022) & (df["quarter"]=="Q3")]["revenue"].sum()
q4_2022    = df[(df["year"]==2022) & (df["quarter"]=="Q4")]["revenue"].sum()
q4_growth  = ((q4_2022 - q3_2022) / q3_2022) * 100

print("\n" + "=" * 60)
print("  KEY FINDINGS")
print("=" * 60)
print(f"  1. Best performing category  : {best_cat}")
print(f"  2. Lowest revenue category   : {worst_cat}")
print(f"  3. Peak revenue period       : {best_period[0]} {best_period[1]}")
print(f"  4. Q3→Q4 2022 growth         : +{q4_growth:.1f}% (festive spike)")
print(f"  5. Overall return rate       : {return_rate:.1f}%")
print(f"  6. Best profit margin cat    : {cat_margin['margin'].idxmax()} ({cat_margin['margin'].max():.1f}%)")
print("=" * 60)
print("\n✅ All 8 charts saved to charts/ folder")
print("✅ Analysis complete!")
