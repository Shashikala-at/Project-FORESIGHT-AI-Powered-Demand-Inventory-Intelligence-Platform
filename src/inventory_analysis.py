import pandas as pd
import os

print("=" * 60)
print("FORESIGHT - INVENTORY INTELLIGENCE")
print("=" * 60)

# Load engineered dataset
df = pd.read_csv("data/processed/foresight_features.csv")

# Select inventory-related columns
inventory = df[
    [
        "store_id",
        "sku_id",
        "sku_name",
        "category",
        "stock_on_hand",
        "reorder_point",
        "safety_stock",
    ]
].drop_duplicates(subset=["store_id", "sku_id"])

# Inventory Classification
def classify(row):
    if row["stock_on_hand"] == 0:
        return "No Inventory Data"
    elif row["stock_on_hand"] <= row["reorder_point"]:
        return "Stockout Risk"
    elif row["stock_on_hand"] <= row["reorder_point"] + row["safety_stock"]:
        return "Low Stock"
    else:
        return "Healthy"

inventory["inventory_status"] = inventory.apply(classify, axis=1)

# Recommended reorder quantity
inventory["recommended_order_qty"] = inventory.apply(
    lambda row: max(
        (row["reorder_point"] + row["safety_stock"]) - row["stock_on_hand"],
        0,
    ),
    axis=1,
)

# Save results
os.makedirs("data/processed", exist_ok=True)

inventory.to_csv(
    "data/processed/inventory_analysis.csv",
    index=False,
)

print("\nInventory Summary")
print("-" * 30)
print(inventory["inventory_status"].value_counts())

print("\nSaved:")
print("data/processed/inventory_analysis.csv")