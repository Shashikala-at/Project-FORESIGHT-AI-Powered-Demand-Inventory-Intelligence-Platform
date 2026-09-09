import pandas as pd

files = [
    "sales_transactions.csv",
    "sku_master.csv",
    "inventory_snapshot.csv",
    "store_master.csv",
    "customer_master.csv",
    "promotions.csv",
    "sku_inventory_flags.csv"
]

base_path = "data/Kaggle/"

for file in files:
    print("=" * 70)
    print(f"FILE: {file}")
    print("=" * 70)

    df = pd.read_csv(base_path + file)

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\n")