import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("superstore.csv")

sns.set_theme(style="whitegrid")

save_path = r"D:\Anirudh Engineering\data_viz_project"

# ─────────────────────────────────────────
# CHART 4 — Scatter plot: Sales vs Profit
# ─────────────────────────────────────────
plt.figure(figsize=(9, 6))
sns.scatterplot(data=df, x="Sales", y="Profit", hue="Category", palette="Set2", s=80, alpha=0.7)
plt.title("Sales vs Profit by Category", fontsize=16)
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.legend(title="Category")
plt.tight_layout()
plt.savefig(f"{save_path}\\chart4_scatter.png")
plt.show()
print("Chart 4 saved!")

# ─────────────────────────────────────────
# CHART 5 — Heatmap: Profit by Category & Region
# ─────────────────────────────────────────
plt.figure(figsize=(9, 5))
heatmap_data = df.pivot_table(values="Profit", index="Category", columns="Region", aggfunc="mean")
sns.heatmap(heatmap_data, annot=True, fmt=".0f", cmap="Blues", linewidths=0.5)
plt.title("Average Profit by Category and Region", fontsize=16)
plt.tight_layout()
plt.savefig(f"{save_path}\\chart5_heatmap.png")
plt.show()
print("Chart 5 saved!")

# ─────────────────────────────────────────
# CHART 6 — Box plot: Sales distribution by Segment
# ─────────────────────────────────────────
plt.figure(figsize=(9, 6))
sns.boxplot(data=df, x="Segment", y="Sales", hue="Segment", palette="Blues", legend=False)
plt.title("Sales Distribution by Segment", fontsize=16)
plt.xlabel("Segment")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(f"{save_path}\\chart6_boxplot.png")
plt.show()
print("Chart 6 saved!")

print("\nAll advanced charts created and saved successfully!")