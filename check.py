from pathlib import Path

import pandas as pd


orders = pd.read_csv(Path(__file__).with_name("orders.csv"))

print(f"Total rows: {len(orders)}")
print("Column names:", list(orders.columns))
print("First 3 rows:")
print(orders.head(3))
