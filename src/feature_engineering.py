import pandas as pd
import os

print("=" * 60)
print("FORESIGHT - FEATURE ENGINEERING")
print("=" * 60)

df = pd.read_csv("data/processed/foresight_kaggle_dataset.csv")

# -----------------------------
# Convert dates
# -----------------------------
df["date"] = pd.to_datetime(df["date"])

# Calendar Features
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["day_of_week"] = df["date"].dt.dayofweek
df["week"] = df["date"].dt.isocalendar().week.astype(int)
df["quarter"] = df["date"].dt.quarter

# Weekend
df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)

# Promotion Flag
df["promotion_active"] = df["promo_id"].notna().astype(int)

# Profit
df["profit"] = df["total_value"] - (df["cost_price"] * df["quantity"])

# Fill missing inventory values
inventory_cols = [
    "stock_on_hand",
    "reorder_point",
    "safety_stock"
]

df[inventory_cols] = df[inventory_cols].fillna(0)

# Save processed features
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/foresight_features.csv",
    index=False
)

print("\nFeature Engineering Completed!")
print("Final Shape:", df.shape)

print("\nNew Features Added:")
print([
    "year",
    "month",
    "day",
    "day_of_week",
    "week",
    "quarter",
    "is_weekend",
    "promotion_active",
    "profit"
])

print("\nSaved:")
print("data/processed/foresight_features.csv")