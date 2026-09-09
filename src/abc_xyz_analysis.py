import pandas as pd
import numpy as np
import os


print("=" * 60)
print("FORESIGHT - ABC XYZ INVENTORY ANALYSIS")
print("=" * 60)


# --------------------------------------------------
# Load Feature Dataset
# --------------------------------------------------

INPUT_FILE = "data/processed/foresight_features.csv"

OUTPUT_FILE = "data/processed/abc_xyz_analysis.csv"


print("\nLoading dataset...")

df = pd.read_csv(INPUT_FILE)

print(f"Dataset loaded: {df.shape}")


# --------------------------------------------------
# ABC ANALYSIS
# Based on Revenue Contribution
# --------------------------------------------------

print("\nPerforming ABC Analysis...")


product_revenue = (
    df.groupby("sku_id")["total_value"]
    .sum()
    .reset_index()
)

product_revenue = product_revenue.sort_values(
    "total_value",
    ascending=False
)

product_revenue["revenue_percentage"] = (
    product_revenue["total_value"]
    / product_revenue["total_value"].sum()
) * 100

product_revenue["cumulative_percentage"] = (
    product_revenue["revenue_percentage"]
    .cumsum()
)


def abc_class(cumulative):

    if cumulative <= 80:
        return "A"

    elif cumulative <= 95:
        return "B"

    else:
        return "C"


product_revenue["ABC_Class"] = (
    product_revenue["cumulative_percentage"]
    .apply(abc_class)
)


# --------------------------------------------------
# XYZ ANALYSIS
# Based on Demand Variability
# --------------------------------------------------

print("Performing XYZ Analysis...")


df["date"] = pd.to_datetime(df["date"])


# Calculate monthly demand
monthly_demand = (
    df.groupby(
        [
            "sku_id",
            df["date"].dt.to_period("M")
        ]
    )["quantity"]
    .sum()
    .reset_index()
)

monthly_demand.columns = [
    "sku_id",
    "month",
    "quantity"
]


# Calculate mean demand
demand_stats = (
    monthly_demand
    .groupby("sku_id")["quantity"]
    .agg(
        mean_demand="mean",
        std_demand="std"
    )
    .reset_index()
)


# Avoid division by zero

demand_stats["std_demand"] = (
    demand_stats["std_demand"]
    .fillna(0)
)

demand_stats["mean_demand"] = (
    demand_stats["mean_demand"]
    .replace(0, np.nan)
)


# Coefficient of Variation

demand_stats["CV"] = (
    demand_stats["std_demand"]
    / demand_stats["mean_demand"]
)

demand_stats["CV"] = (
    demand_stats["CV"]
    .fillna(0)
)


def xyz_class(cv):

    if cv <= 0.50:
        return "X"

    elif cv <= 1.00:
        return "Y"

    else:
        return "Z"


demand_stats["XYZ_Class"] = (
    demand_stats["CV"]
    .apply(xyz_class)
)


# --------------------------------------------------
# Combine ABC + XYZ
# --------------------------------------------------

print("Combining ABC and XYZ classifications...")


result = pd.merge(
    product_revenue,
    demand_stats,
    on="sku_id",
    how="left"
)


result["ABC_XYZ_Class"] = (
    result["ABC_Class"]
    + result["XYZ_Class"]
)


# --------------------------------------------------
# Save Results
# --------------------------------------------------

os.makedirs(
    "data/processed",
    exist_ok=True
)


result.to_csv(
    OUTPUT_FILE,
    index=False
)


# --------------------------------------------------
# Summary
# --------------------------------------------------

print("\n" + "=" * 60)
print("ABC CLASSIFICATION")
print("=" * 60)

print(
    result["ABC_Class"]
    .value_counts()
    .sort_index()
)


print("\n" + "=" * 60)
print("XYZ CLASSIFICATION")
print("=" * 60)

print(
    result["XYZ_Class"]
    .value_counts()
    .sort_index()
)


print("\n" + "=" * 60)
print("ABC-XYZ CLASSIFICATION")
print("=" * 60)

print(
    result["ABC_XYZ_Class"]
    .value_counts()
    .sort_index()
)


print("\nAnalysis completed successfully!")

print(
    f"Saved to: {OUTPUT_FILE}"
)