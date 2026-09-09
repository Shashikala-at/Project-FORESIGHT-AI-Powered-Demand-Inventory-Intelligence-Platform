import pandas as pd
import os

print("=" * 60)
print("FORESIGHT - RECOMMENDATION ENGINE")
print("=" * 60)

# Load inventory analysis
df = pd.read_csv("data/processed/inventory_analysis.csv")

# Generate recommendations
def recommendation(status):
    if status == "Stockout Risk":
        return "Reorder Immediately"
    elif status == "Low Stock":
        return "Increase Safety Stock"
    elif status == "Healthy":
        return "Maintain Current Stock"
    else:
        return "Review Inventory Data"

df["recommendation"] = df["inventory_status"].apply(recommendation)

# Priority levels
def priority(status):
    if status == "Stockout Risk":
        return "High"
    elif status == "Low Stock":
        return "Medium"
    elif status == "Healthy":
        return "Low"
    else:
        return "Unknown"

df["priority"] = df["inventory_status"].apply(priority)

# Save recommendations
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/inventory_recommendations.csv"
df.to_csv(output_file, index=False)

print("\nRecommendation Summary")
print("-" * 30)
print(df["recommendation"].value_counts())

print("\nPriority Summary")
print("-" * 30)
print(df["priority"].value_counts())

print(f"\nRecommendations saved to:\n{output_file}")