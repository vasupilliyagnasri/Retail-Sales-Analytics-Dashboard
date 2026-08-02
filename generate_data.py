import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

products = {
    "Laptop": ("Electronics", 55000),
    "Phone": ("Electronics", 25000),
    "Monitor": ("Electronics", 18000),
    "Headphones": ("Electronics", 2500),
    "Keyboard": ("Accessories", 1800),
    "Mouse": ("Accessories", 900),
    "Desk": ("Furniture", 12000),
    "Chair": ("Furniture", 6500),
    "Printer": ("Electronics", 14000),
    "Tablet": ("Electronics", 30000),
}

regions = ["North", "South", "East", "West"]

start_date = datetime(2025, 1, 1)

rows = []

for i in range(1, 1001):

    product = random.choice(list(products.keys()))
    category, price = products[product]

    quantity = random.randint(1, 8)

    date = start_date + timedelta(days=random.randint(0, 364))

    rows.append([
        1000 + i,
        date.strftime("%Y-%m-%d"),
        product,
        category,
        quantity,
        price,
        random.choice(regions)
    ])

df = pd.DataFrame(
    rows,
    columns=[
        "Order_ID",
        "Date",
        "Product",
        "Category",
        "Quantity",
        "Price",
        "Region"
    ]
)

df.to_csv("sales_data.csv", index=False)

print(df.head())
print(df.shape)