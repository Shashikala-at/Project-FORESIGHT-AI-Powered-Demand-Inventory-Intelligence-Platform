import pandas as pd
import matplotlib.pyplot as plt
import os

# Load processed dataset
df = pd.read_csv("data/processed/foresight_kaggle_dataset.csv")

# Create reports folder
os.makedirs("reports", exist_ok=True)

print("=" * 60)
print("FORESIGHT - EXPLORATORY DATA ANALYSIS")
print("=" * 60)

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# -----------------------------
# Daily Sales Trend
# -----------------------------
daily_sales = df.groupby("date")["quantity"].sum()

plt.figure(figsize=(12,5))
daily_sales.plot()
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Units Sold")
plt.grid(True)
plt.tight_layout()
plt.savefig("reports/01_daily_sales_trend.png")
plt.close()

# -----------------------------
# Monthly Sales
# -----------------------------
monthly_sales = df.groupby(df["date"].dt.to_period("M"))["quantity"].sum()

plt.figure(figsize=(12,5))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.grid(True)
plt.tight_layout()
plt.savefig("reports/02_monthly_sales.png")
plt.close()

# -----------------------------
# Top 10 Products
# -----------------------------
top_products = (
    df.groupby("sku_name")["quantity"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(10,6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Selling Products")
plt.xlabel("Units Sold")
plt.tight_layout()
plt.savefig("reports/03_top_products.png")
plt.close()

print("\nEDA completed successfully!")
print("Charts saved in reports/")