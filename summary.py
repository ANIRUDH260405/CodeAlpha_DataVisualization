import pandas as pd

df = pd.read_csv("superstore.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

save_path = r"D:\Anirudh Engineering\data_viz_project"

print("=" * 50)
print("   SUPERSTORE SALES — DATA STORY SUMMARY")
print("=" * 50)

print("\n DATASET OVERVIEW")
print(f"  Total Orders      : {len(df)}")
print(f"  Total Sales       : ${df['Sales'].sum():,.2f}")
print(f"  Total Profit      : ${df['Profit'].sum():,.2f}")
print(f"  Avg Order Value   : ${df['Sales'].mean():,.2f}")
print(f"  Loss-making Orders: {len(df[df['Profit'] < 0])}")

print("\n TOP PERFORMING REGION")
top_region = df.groupby("Region")["Sales"].sum().idxmax()
top_region_sales = df.groupby("Region")["Sales"].sum().max()
print(f"  {top_region} — ${top_region_sales:,.2f} in total sales")

print("\n TOP PERFORMING CATEGORY")
top_cat = df.groupby("Category")["Sales"].sum().idxmax()
top_cat_sales = df.groupby("Category")["Sales"].sum().max()
print(f"  {top_cat} — ${top_cat_sales:,.2f} in total sales")

print("\n MOST PROFITABLE CATEGORY")
top_profit_cat = df.groupby("Category")["Profit"].sum().idxmax()
top_profit = df.groupby("Category")["Profit"].sum().max()
print(f"  {top_profit_cat} — ${top_profit:,.2f} total profit")

print("\n LEAST PROFITABLE REGION")
low_region = df.groupby("Region")["Profit"].sum().idxmin()
low_profit = df.groupby("Region")["Profit"].sum().min()
print(f"  {low_region} — ${low_profit:,.2f} total profit")

print("\n BEST MONTH FOR SALES")
df["Month"] = df["Order_Date"].dt.to_period("M")
best_month = df.groupby("Month")["Sales"].sum().idxmax()
best_month_sales = df.groupby("Month")["Sales"].sum().max()
print(f"  {best_month} — ${best_month_sales:,.2f}")

print("\n" + "=" * 50)
print("  Dashboard saved as dashboard.png")
print("  Charts saved as chart1 through chart6")
print("=" * 50)

# Save summary to a text file
with open(f"{save_path}\\summary.txt", "w") as f:
    f.write("SUPERSTORE SALES SUMMARY\n\n")
    f.write(f"Total Orders: {len(df)}\n")
    f.write(f"Total Sales: ${df['Sales'].sum():,.2f}\n")
    f.write(f"Total Profit: ${df['Profit'].sum():,.2f}\n")
    f.write(f"Top Region: {top_region}\n")
    f.write(f"Top Category: {top_cat}\n")
    f.write(f"Best Month: {best_month}\n")

print("\nSummary saved to summary.txt!")