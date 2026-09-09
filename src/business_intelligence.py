import pandas as pd
import os

print("=" * 60)
print("FORESIGHT - BUSINESS INTELLIGENCE")
print("=" * 60)

# Load processed dataset
df = pd.read_csv("data/processed/foresight_features.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Create reports folder
os.makedirs("reports", exist_ok=True)

# ----------------------------------------------------
# KPI Summary
# ----------------------------------------------------
kpis = {
    "Total Revenue": df["total_value"].sum(),
    "Total Transactions": len(df),
    "Total Products": df["sku_id"].nunique(),
    "Total Stores": df["store_id"].nunique(),
    "Average Order Value": df["total_value"].mean()
}

kpi_df = pd.DataFrame(
    list(kpis.items()),
    columns=["Metric", "Value"]
)

kpi_df.to_csv("reports/kpi_summary.csv", index=False)

# ----------------------------------------------------
# Revenue by Category
# ----------------------------------------------------
category_sales = (
    df.groupby("category")["total_value"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

category_sales.to_csv(
    "reports/revenue_by_category.csv",
    index=False
)

# ----------------------------------------------------
# Revenue by Store
# ----------------------------------------------------
store_sales = (
    df.groupby("store_name")["total_value"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

store_sales.to_csv(
    "reports/revenue_by_store.csv",
    index=False
)

# ----------------------------------------------------
# Monthly Revenue
# ----------------------------------------------------
monthly_sales = (
    df.groupby(df["date"].dt.to_period("M"))["total_value"]
    .sum()
    .reset_index()
)

monthly_sales["date"] = monthly_sales["date"].astype(str)

monthly_sales.to_csv(
    "reports/monthly_revenue.csv",
    index=False
)

# ----------------------------------------------------
# Top 20 Products
# ----------------------------------------------------
top_products = (
    df.groupby("sku_name")["quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(20)
    .reset_index()
)

top_products.to_csv(
    "reports/top_20_products.csv",
    index=False
)

# ----------------------------------------------------
# Customer Segments
# ----------------------------------------------------
customer_segments = (
    df.groupby("loyalty_segment")["total_value"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

customer_segments.to_csv(
    "reports/customer_segments.csv",
    index=False
)

# ----------------------------------------------------
# Promotion Performance
# ----------------------------------------------------
promotion_sales = (
    df.groupby("promotion_active")["total_value"]
    .sum()
    .reset_index()
)

promotion_sales["promotion_active"] = promotion_sales[
    "promotion_active"
].replace({
    0: "No Promotion",
    1: "Promotion"
})

promotion_sales.to_csv(
    "reports/promotion_performance.csv",
    index=False
)

print("\nBusiness Intelligence Reports Generated Successfully!\n")

print("Generated Reports:")
print("- KPI Summary")
print("- Revenue by Category")
print("- Revenue by Store")
print("- Monthly Revenue")
print("- Top 20 Products")
print("- Customer Segments")
print("- Promotion Performance")

print("\nSaved in reports/")