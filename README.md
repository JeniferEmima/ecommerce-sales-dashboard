# 📊 E-Commerce Sales Dashboard

A complete end-to-end Data Analysis project analyzing 5,000+ e-commerce orders across 2 years (2022–2023) using Python — covering data generation, cleaning, EDA, visualization, and business insights.

---

## 🖼️ Dashboard Preview

![Dashboard Overview](charts/00_dashboard_overview.png)

---

## 📁 Project Structure

```
ecommerce-sales-dashboard/
│
├── data/
│   └── ecommerce_sales.csv        # Generated dataset (5,000 orders)
│
├── charts/
│   ├── 00_dashboard_overview.png  # Combined 4-panel dashboard
│   ├── 01_monthly_revenue_trend.png
│   ├── 02_revenue_by_category.png
│   ├── 03_profit_margin_by_category.png
│   ├── 04_regional_revenue_pie.png
│   ├── 05_quarterly_comparison.png
│   ├── 06_top10_subcategories.png
│   ├── 07_channel_and_payment.png
│   └── 08_discount_and_returns.png
│
├── scripts/
│   ├── generate_data.py           # Step 1: Generate dataset
│   ├── analysis.py                # Step 2: Full EDA + 8 charts
│   └── dashboard.py               # Step 3: Combined dashboard
│
├── requirements.txt
└── README.md
```

---

## 🔧 Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Core language |
| Pandas | Data cleaning & transformation |
| NumPy | Numerical operations |
| Matplotlib | Charts & visualizations |
| Seaborn | Statistical plots (heatmaps, scatter) |
| Excel / Power BI | (Optional) Dashboard extension |

---

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/JeniferEmima/ecommerce-sales-dashboard.git
cd ecommerce-sales-dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the dataset
python scripts/generate_data.py

# 4. Run the full analysis (outputs 8 charts)
python scripts/analysis.py

# 5. Generate the combined dashboard
python scripts/dashboard.py
```

---

## 📌 Dataset Overview

| Field | Description |
|-------|-------------|
| `order_id` | Unique order identifier |
| `order_date` | Date of purchase (2022–2023) |
| `region` | North / South / East / West |
| `category` | Electronics, Clothing, Books, etc. |
| `subcategory` | Specific product type |
| `channel` | Website / Mobile App / Marketplace |
| `payment_method` | UPI / Credit Card / COD / etc. |
| `unit_price` | Price per item (₹) |
| `quantity` | Units ordered |
| `discount_pct` | Discount applied (%) |
| `revenue` | Final revenue after discount |
| `profit` | Profit earned on order |
| `returned` | Whether order was returned (0/1) |

---

## 📊 Key Findings

1. **Electronics dominates revenue** — highest absolute sales across both years
2. **Q4 festive spike** — Q4 revenue surges ~25–30% vs Q3 every year (Diwali/Christmas effect)
3. **North region leads** with ~30% revenue share; West is the lowest
4. **Mobile App growing fast** — 2023 shows higher mobile conversions vs 2022
5. **High discount ≠ high profit** — orders with 20–25% discount show the lowest profit margins
6. **Books & Beauty** have the highest profit margins despite lower revenue volume
7. **Return rate: 8%** — Electronics returns are highest, suggesting need for better product descriptions

---

## 💡 Business Recommendations

- **Double down on Q4 marketing** — allocate 40% of ad budget to Oct–Dec
- **Reduce Electronics discounts** — maintain profitability without aggressive discounting
- **Invest in Mobile App UX** — growing channel with strong conversion potential
- **Improve Electronics product listings** — reduce 8% return rate by adding better specs & images
- **Expand Books & Beauty** — high margin categories with room to grow revenue

---

## 👩‍💻 Author

**Jenifer Emima**
MERN Stack Developer → Data Analyst
📧 jeniferemima.77@gmail.com
🔗 [LinkedIn](https://linkedin.com/in/jenifer-emima-15a6ba211)
⚙ [GitHub](https://github.com/JeniferEmima)

---

## 📄 License

MIT License — free to use and modify.
