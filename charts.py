import os
print("Saving files to:", os.getcwd())
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("superstore.csv")

# Set a clean style for all charts
sns.set_theme(style="whitegrid")

# ─────────────────────────────────────────
# CHART 1 — Bar chart: Sales by Category
# ─────────────────────────────────────────
plt.figure(figsize=(8, 5))
category_sales = df.groupby("Category")["Sales"].sum().reset_index()
sns.barplot(data=category_sales, x="Category", y="Sales", hue="Category", palette="Blues_d", legend=False)
plt.title("Total Sales by Category", fontsize=16)
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig(r"D:\Anirudh Engineering\data_viz_project\chart1_bar.png")
plt.show()
print("Chart 1 saved!")

# ─────────────────────────────────────────
# CHART 2 — Line chart: Sales over Time
# ─────────────────────────────────────────
plt.figure(figsize=(12, 5))
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()
monthly_sales["Month"] = monthly_sales["Month"].astype(str)
plt.plot(monthly_sales["Month"], monthly_sales["Sales"], marker="o", color="steelblue", linewidth=2)
plt.title("Monthly Sales Trend", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(r"D:\Anirudh Engineering\data_viz_project\chart2_line.png")
plt.show()
print("Chart 2 saved!")

# ─────────────────────────────────────────
# CHART 3 — Pie chart: Sales by Region
# ─────────────────────────────────────────
plt.figure(figsize=(7, 7))
region_sales = df.groupby("Region")["Sales"].sum()
plt.pie(region_sales, labels=region_sales.index, autopct="%1.1f%%",
        colors=sns.color_palette("Blues", len(region_sales)))
plt.title("Sales Distribution by Region", fontsize=16)
plt.tight_layout()
plt.savefig(r"D:\Anirudh Engineering\data_viz_project\chart3_pie.png")
plt.show()
print("Chart 3 saved!")

print("\nAll 3 charts created and saved successfully!")