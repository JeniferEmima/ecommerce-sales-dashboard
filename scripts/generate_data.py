"""
generate_data.py
----------------
Generates a realistic e-commerce sales dataset and saves to data/ecommerce_sales.csv
Run: python scripts/generate_data.py
"""

import pandas as pd
import numpy as np
import os

np.random.seed(42)

# Config
N = 5000
REGIONS = ["North", "South", "East", "West"]
CATEGORIES = ["Electronics", "Clothing", "Home & Kitchen", "Books", "Sports", "Beauty"]
SUBCATEGORIES = {
    "Electronics":     ["Mobile", "Laptop", "Headphones", "Camera", "Tablet"],
    "Clothing":        ["Men's Wear", "Women's Wear", "Kids", "Footwear", "Accessories"],
    "Home & Kitchen":  ["Cookware", "Furniture", "Decor", "Appliances", "Bedding"],
    "Books":           ["Fiction", "Non-Fiction", "Academic", "Comics", "Self-Help"],
    "Sports":          ["Fitness", "Cricket", "Football", "Yoga", "Outdoor"],
    "Beauty":          ["Skincare", "Haircare", "Makeup", "Fragrances", "Wellness"],
}
PAYMENT = ["Credit Card", "Debit Card", "UPI", "Net Banking", "COD"]
CHANNELS = ["Website", "Mobile App", "Marketplace"]

# Date range: Jan 2022 – Dec 2023 (2 full years)
dates = pd.date_range("2022-01-01", "2023-12-31", freq="D")

# Build rows
rows = []
for i in range(1, N + 1):
    category = np.random.choice(CATEGORIES)
    subcategory = np.random.choice(SUBCATEGORIES[category])
    region = np.random.choice(REGIONS, p=[0.30, 0.25, 0.25, 0.20])
    channel = np.random.choice(CHANNELS, p=[0.45, 0.35, 0.20])
    payment = np.random.choice(PAYMENT)

    # Price ranges by category
    price_ranges = {
        "Electronics": (5000, 80000),
        "Clothing":    (300, 5000),
        "Home & Kitchen": (500, 20000),
        "Books":       (150, 1200),
        "Sports":      (400, 8000),
        "Beauty":      (200, 3000),
    }
    lo, hi = price_ranges[category]
    unit_price = round(np.random.uniform(lo, hi), 2)
    quantity = np.random.choice([1, 1, 1, 2, 2, 3], p=[0.4, 0.2, 0.1, 0.15, 0.1, 0.05])
    discount_pct = np.random.choice([0, 5, 10, 15, 20, 25], p=[0.3, 0.15, 0.25, 0.15, 0.1, 0.05])
    discount_amt = round(unit_price * quantity * discount_pct / 100, 2)
    revenue = round(unit_price * quantity - discount_amt, 2)
    profit_margin = np.random.uniform(0.08, 0.35)
    profit = round(revenue * profit_margin, 2)

    # Seasonal date weighting (Q4 spike)
    month_weights = [0.06, 0.06, 0.08, 0.08, 0.08, 0.07,
                     0.07, 0.08, 0.09, 0.09, 0.12, 0.12]
    month = np.random.choice(range(1, 13), p=month_weights)
    year  = np.random.choice([2022, 2023])
    max_day = pd.Timestamp(year, month, 1).days_in_month
    day = np.random.randint(1, max_day + 1)
    order_date = pd.Timestamp(year, month, day)

    ship_days = np.random.choice([1, 2, 3, 4, 5, 7], p=[0.1, 0.25, 0.30, 0.20, 0.10, 0.05])
    ship_date = order_date + pd.Timedelta(days=int(ship_days))
    returned = np.random.choice([0, 1], p=[0.92, 0.08])

    rows.append({
        "order_id":       f"ORD-{i:05d}",
        "order_date":     order_date.strftime("%Y-%m-%d"),
        "ship_date":      ship_date.strftime("%Y-%m-%d"),
        "ship_days":      ship_days,
        "year":           year,
        "month":          month,
        "quarter":        f"Q{((month - 1) // 3) + 1}",
        "region":         region,
        "category":       category,
        "subcategory":    subcategory,
        "channel":        channel,
        "payment_method": payment,
        "unit_price":     unit_price,
        "quantity":       quantity,
        "discount_pct":   discount_pct,
        "discount_amt":   discount_amt,
        "revenue":        revenue,
        "profit":         profit,
        "returned":       returned,
    })

df = pd.DataFrame(rows)
os.makedirs("data", exist_ok=True)
df.to_csv("data/ecommerce_sales.csv", index=False)
print(f"✅ Dataset generated: {len(df)} rows → data/ecommerce_sales.csv")
print(df.head(3).to_string())
