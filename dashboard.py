import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("superstore.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M")

sns.set_theme(style="whitegrid")

save_path = r"D:\Anirudh Engineering\data_viz_project"

# ─────────────────────────────────────────
# Create a 2x3 dashboard layout
# ─────────────────────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle("Superstore Sales Dashboard", fontsize=22, fontweight="bold", y=1.01)

# ── Chart 1: Bar — Sales by Category ──
category_sales = df.groupby("Category")["Sales"].sum().reset_index()
sns.barplot(ax=axes[0, 0], data=category_sales, x="Category", y="Sales",
            hue="Category", palette="Blues_d", legend=False)
axes[0, 0].set_title("Total Sales by Category")
axes[0, 0].set_xlabel("Category")
axes[0, 0].set_ylabel("Total Sales")

# ── Chart 2: Line — Monthly Sales Trend ──
monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()
monthly_sales["Month"] = monthly_sales["Month"].astype(str)
axes[0, 1].plot(monthly_sales["Month"], monthly_sales["Sales"],
                marker="o", color="steelblue", linewidth=2)
axes[0, 1].set_title("Monthly Sales Trend")
axes[0, 1].set_xlabel("Month")
axes[0, 1].set_ylabel("Total Sales")
axes[0, 1].tick_params(axis="x", rotation=45)

# ── Chart 3: Pie — Sales by Region ──
region_sales = df.groupby("Region")["Sales"].sum()
axes[0, 2].pie(region_sales, labels=region_sales.index, autopct="%1.1f%%",
               colors=sns.color_palette("Blues", len(region_sales)))
axes[0, 2].set_title("Sales by Region")

# ── Chart 4: Scatter — Sales vs Profit ──
sns.scatterplot(ax=axes[1, 0], data=df, x="Sales", y="Profit",
                hue="Category", palette="Set2", s=60, alpha=0.7)
axes[1, 0].set_title("Sales vs Profit by Category")
axes[1, 0].set_xlabel("Sales")
axes[1, 0].set_ylabel("Profit")

# ── Chart 5: Heatmap — Profit by Category & Region ──
heatmap_data = df.pivot_table(values="Profit", index="Category",
                               columns="Region", aggfunc="mean")
sns.heatmap(heatmap_data, ax=axes[1, 1], annot=True, fmt=".0f",
            cmap="Blues", linewidths=0.5)
axes[1, 1].set_title("Avg Profit by Category & Region")

# ── Chart 6: Box — Sales by Segment ──
sns.boxplot(ax=axes[1, 2], data=df, x="Segment", y="Sales",
            hue="Segment", palette="Blues", legend=False)
axes[1, 2].set_title("Sales Distribution by Segment")
axes[1, 2].set_xlabel("Segment")
axes[1, 2].set_ylabel("Sales")

# ─────────────────────────────────────────
# Save and show
# ─────────────────────────────────────────
plt.tight_layout()
plt.savefig(f"{save_path}\\dashboard.png", dpi=150, bbox_inches="tight")
plt.show()
print("Dashboard saved successfully!")