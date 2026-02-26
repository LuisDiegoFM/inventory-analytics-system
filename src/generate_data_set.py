import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# -----------------------------
# CONFIGURACIÓN
# -----------------------------

np.random.seed(42)

NUM_PRODUCTS = 200
NUM_WAREHOUSES = 3
DAYS = 1095  # 3 años
start_date = datetime(2023, 1, 1)

data = []

print("Generating large dataset...")

for warehouse_id in range(1, NUM_WAREHOUSES + 1):

    for product_id in range(1, NUM_PRODUCTS + 1):

        base_demand = np.random.randint(20, 150)
        unit_cost = np.random.uniform(5, 100)
        margin = np.random.uniform(0.15, 0.45)
        unit_price = unit_cost * (1 + margin)

        inventory_level = np.random.randint(2000, 8000)
        reorder_point = np.random.randint(800, 2500)
        lead_time_days = np.random.randint(3, 21)

        for day in range(DAYS):

            date = start_date + timedelta(days=day)

            seasonal_factor = 1 + 0.25 * np.sin(day / 90)
            random_noise = np.random.normal(0, 10)

            units_sold = max(0, int(base_demand * seasonal_factor + random_noise))

            inventory_level -= units_sold

            stockout = 0
            if inventory_level <= 0:
                stockout = 1
                inventory_level = 0

            if inventory_level < reorder_point:
                restock_qty = np.random.randint(2000, 5000)
                inventory_level += restock_qty

            data.append([
                warehouse_id,
                product_id,
                date.strftime("%Y-%m-%d"),
                units_sold,
                inventory_level,
                reorder_point,
                lead_time_days,
                round(unit_cost, 2),
                round(unit_price, 2),
                stockout
            ])

columns = [
    "warehouse_id",
    "product_id",
    "date",
    "units_sold",
    "inventory_level",
    "reorder_point",
    "lead_time_days",
    "unit_cost",
    "unit_price",
    "stockout"
]

df = pd.DataFrame(data, columns=columns)

os.makedirs("data", exist_ok=True)
df.to_csv("data/raw_inventory.csv", index=False, sep=",")

print("Dataset generated successfully!")
print(f"Total rows: {len(df)}")