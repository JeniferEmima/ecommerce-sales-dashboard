"""
dashboard.py
------------
Generates a single combined 4-panel dashboard image — great for README preview.

Run: python scripts/dashboard.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.gridspec as gridspec
import seaborn as sns
import warnings
import os

warnings.filterwarnings("ignore")
os.makedirs("charts", exist_ok=True)

PALETTE = ["#1F4E79", "#2E75B6", "#9DC3E6", "#F4A261", "#E76F51", "#2A9D8F"]
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.dpi": 150})

df = pd.read_csv("data/ecommerce_sales.csv", parse_dates=["order_date"])

# ── Layout ──────────────────────────────────────────────────────────
fig = plt.figure(figsize=(18, 12), facecolor="#F0F4F8")
fig.suptitle("E-Commerce Sales Dashboard  |  2022–2023",
             fontsize=20, fontweight="bold", color="#1F4E79", y=0.98)

gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35)

ax1 = fig.add_subplot(gs[0, :2])   # Monthly trend — wide
ax2 = fig.add_subplot(gs[0, 2])    # Category pie
ax3 = fig.add_subplot(gs[1, 0])    # Quarterly grouped bar
ax4 = fig.add_subplot(gs[1, 1])    # Region bar
ax5 = fig.add_subplot(gs[1, 2])    # Top subcats (horizontal)

for ax in [ax1, ax2, ax3, ax4, ax5]:
    ax.set_facecolor("white")

# ── KPI Banner ──────────────────────────────────────────────────────
total_rev    = df["revenue"].sum()
total_profit = df["profit"].sum()
total_orders = len(df)
avg_order    = df["revenue"].mean()

kpi_texts = [
    f"Total Revenue\n₹{total_rev/1e6:.1f}M",
    f"Total Profit\n₹{total_profit/1e6:.1f}M",
    f"Total Orders\n{total_orders:,}",
    f"Avg Order Value\n₹{avg_order:,.0f}",
]
kpi_colors = ["#1F4E79", "#2A9D8F", "#2E75B6", "#F4A261"]
for i, (text, color) in enumerate(zip(kpi_texts, kpi_colors)):
    fig.text(0.13 + i * 0.195, 0.935, text,
             ha="center", va="top", fontsize=12, fontweight="bold",
             color="white",
             bbox=dict(boxstyle="round,pad=0.5", facecolor=color, edgecolor="none", alpha=0.9))

# ── Chart 1: Monthly Revenue Trend ──────────────────────────────────
monthly = df.groupby(["year", "month"])["revenue"].sum().reset_index()
month_labels = ["J","F","M","A","M","J","J","A","S","O","N","D"]
for year, color, marker in zip([2022, 2023], ["#2E75B6", "#F4A261"], ["o", "s"]):
    s = monthly[monthly["year"] == year].sort_values("month")
    ax1.plot(s["month"], s["revenue"] / 1e6, marker=marker,
             linewidth=2, markersize=5, label=str(year), color=color)
ax1.set_xticks(range(1, 13))
ax1.set_xticklabels(month_labels, fontsize=9)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
ax1.set_title("Monthly Revenue Trend", fontweight="bold", color="#1F4E79")
ax1.legend(fontsize=9)
ax1.grid(axis="y", alpha=0.3)

# ── Chart 2: Category Pie ────────────────────────────────────────────
cat_rev = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
ax2.pie(cat_rev.values, labels=cat_rev.index, autopct="%1.0f%%",
        colors=PALETTE, startangle=140,
        textprops={"fontsize": 8},
        wedgeprops={"edgecolor": "white", "linewidth": 1.5})
ax2.set_title("Revenue by Category", fontweight="bold", color="#1F4E79")

# ── Chart 3: Quarterly Comparison ────────────────────────────────────
quarterly = df.groupby(["year", "quarter"])["revenue"].sum().unstack(0)
x = np.arange(4)
w = 0.35
ax3.bar(x - w/2, quarterly[2022].values / 1e6, w, label="2022", color="#2E75B6")
ax3.bar(x + w/2, quarterly[2023].values / 1e6, w, label="2023", color="#F4A261")
ax3.set_xticks(x)
ax3.set_xticklabels(["Q1","Q2","Q3","Q4"], fontsize=9)
ax3.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
ax3.set_title("Quarterly Revenue", fontweight="bold", color="#1F4E79")
ax3.legend(fontsize=8)
ax3.grid(axis="y", alpha=0.3)

# ── Chart 4: Region Bar ──────────────────────────────────────────────
reg = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
ax4.bar(reg.index, reg.values / 1e6, color=PALETTE[:4])
ax4.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
ax4.set_title("Revenue by Region", fontweight="bold", color="#1F4E79")
ax4.grid(axis="y", alpha=0.3)
for i, (r, v) in enumerate(zip(reg.index, reg.values)):
    ax4.text(i, v/1e6 + 0.2, f"₹{v/1e6:.1f}M", ha="center", fontsize=8, fontweight="bold")

# ── Chart 5: Top 5 Subcategories ─────────────────────────────────────
top5 = df.groupby("subcategory")["revenue"].sum().nlargest(5).sort_values()
ax5.barh(top5.index, top5.values / 1e6, color="#2E75B6")
ax5.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
ax5.set_title("Top 5 Subcategories", fontweight="bold", color="#1F4E79")
for i, (sub, val) in enumerate(zip(top5.index, top5.values)):
    ax5.text(val/1e6 + 0.05, i, f"₹{val/1e6:.1f}M", va="center", fontsize=8)

plt.savefig("charts/00_dashboard_overview.png", bbox_inches="tight", facecolor="#F0F4F8")
plt.close()
print("✅ Dashboard saved: charts/00_dashboard_overview.png")
