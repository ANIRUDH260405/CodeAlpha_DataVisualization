import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ─────────────────────────────────────────
# Page config
# ─────────────────────────────────────────
st.set_page_config(page_title="Superstore Dashboard", layout="wide")
st.title("Superstore Sales Dashboard")
st.markdown("Interactive dashboard built with Python & Streamlit")

# ─────────────────────────────────────────
# Load data
# ─────────────────────────────────────────
df = pd.read_csv("superstore.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M")

# ─────────────────────────────────────────
# Sidebar filters
# ─────────────────────────────────────────
st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

segments = st.sidebar.multiselect(
    "Select Segment",
    options=df["Segment"].unique(),
    default=df["Segment"].unique()
)

# Filter the dataframe
filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories)) &
    (df["Segment"].isin(segments))
]

# ─────────────────────────────────────────
# Metric cards
# ─────────────────────────────────────────
st.markdown("### Key Metrics")
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", len(filtered_df))
col2.metric("Total Sales", f"${filtered_df['Sales'].sum():,.0f}")
col3.metric("Total Profit", f"${filtered_df['Profit'].sum():,.0f}")
col4.metric("Loss-making Orders", len(filtered_df[filtered_df["Profit"] < 0]))

st.markdown("---")

# ─────────────────────────────────────────
# Row 1 — Bar chart & Line chart
# ─────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("Total Sales by Category")
    fig, ax = plt.subplots(figsize=(6, 4))
    cat_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()
    sns.barplot(data=cat_sales, x="Category", y="Sales",
                hue="Category", palette="Blues_d", legend=False, ax=ax)
    ax.set_xlabel("Category")
    ax.set_ylabel("Total Sales")
    st.pyplot(fig)
    plt.close()

with col2:
    st.subheader("Monthly Sales Trend")
    fig, ax = plt.subplots(figsize=(6, 4))
    monthly = filtered_df.groupby("Month")["Sales"].sum().reset_index()
    monthly["Month"] = monthly["Month"].astype(str)
    ax.plot(monthly["Month"], monthly["Sales"],
            marker="o", color="steelblue", linewidth=2)
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

st.markdown("---")

# ─────────────────────────────────────────
# Row 2 — Pie chart & Heatmap
# ─────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales by Region")
    fig, ax = plt.subplots(figsize=(5, 5))
    region_sales = filtered_df.groupby("Region")["Sales"].sum()
    ax.pie(region_sales, labels=region_sales.index, autopct="%1.1f%%",
           colors=sns.color_palette("Blues", len(region_sales)))
    st.pyplot(fig)
    plt.close()

with col2:
    st.subheader("Avg Profit by Category & Region")
    fig, ax = plt.subplots(figsize=(6, 4))
    heatmap_data = filtered_df.pivot_table(
        values="Profit", index="Category", columns="Region", aggfunc="mean")
    sns.heatmap(heatmap_data, annot=True, fmt=".0f",
                cmap="Blues", linewidths=0.5, ax=ax)
    st.pyplot(fig)
    plt.close()

st.markdown("---")

# ─────────────────────────────────────────
# Row 3 — Scatter & Box plot
# ─────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales vs Profit")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.scatterplot(data=filtered_df, x="Sales", y="Profit",
                    hue="Category", palette="Set2", s=60, alpha=0.7, ax=ax)
    ax.set_xlabel("Sales")
    ax.set_ylabel("Profit")
    st.pyplot(fig)
    plt.close()

with col2:
    st.subheader("Sales Distribution by Segment")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.boxplot(data=filtered_df, x="Segment", y="Sales",
                hue="Segment", palette="Blues", legend=False, ax=ax)
    ax.set_xlabel("Segment")
    ax.set_ylabel("Sales")
    st.pyplot(fig)
    plt.close()

st.markdown("---")

# ─────────────────────────────────────────
# Raw data table
# ─────────────────────────────────────────
st.subheader("Raw Data")
st.dataframe(filtered_df, use_container_width=True)
st.caption(f"Showing {len(filtered_df)} of {len(df)} records")