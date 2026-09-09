import pandas as pd
import os

print("=" * 60)
print("FORESIGHT - KAGGLE DATA PIPELINE")
print("=" * 60)

BASE = "data/kaggle/"

print("Loading sales dataset (sample)...")

# Load sample of sales data for development
sales = pd.read_csv(
    BASE + "sales_transactions.csv",
    nrows=300000
)

# Load master datasets
sku = pd.read_csv(BASE + "sku_master.csv")
inventory = pd.read_csv(BASE + "inventory_snapshot.csv")
stores = pd.read_csv(BASE + "store_master.csv")
customers = pd.read_csv(BASE + "customer_master.csv")
promotions = pd.read_csv(BASE + "promotions.csv")

print("Datasets loaded successfully!")

# Merge SKU information
print("Merging SKU data...")
df = sales.merge(
    sku,
    on="sku_id",
    how="left"
)

# Merge Store information
print("Merging Store data...")
df = df.merge(
    stores,
    on="store_id",
    how="left"
)

# Merge Customer information
print("Merging Customer data...")
df = df.merge(
    customers,
    left_on="customer_id",
    right_on="cust_id",
    how="left"
)

# Merge Promotion information
print("Merging Promotion data...")
df = df.merge(
    promotions,
    on="promo_id",
    how="left",
    suffixes=("", "_promo")
)

# Merge Inventory information
print("Merging Inventory data...")
df = df.merge(
    inventory,
    on=["store_id", "sku_id"],
    how="left"
)

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

# Create processed folder if it doesn't exist
os.makedirs("data/processed", exist_ok=True)

# Save processed dataset
output_path = "data/processed/foresight_kaggle_dataset.csv"
df.to_csv(output_path, index=False)

print("\nDataset saved successfully!")
print(f"Location: {output_path}")