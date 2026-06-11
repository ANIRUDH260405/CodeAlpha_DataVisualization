import pandas as pd
import numpy as np

# Create a sample superstore dataset
np.random.seed(42)
n = 500

categories = ['Furniture', 'Technology', 'Office Supplies']
sub_categories = ['Chairs', 'Phones', 'Binders', 'Tables', 'Laptops', 'Pens', 'Desks', 'Monitors', 'Paper']
regions = ['East', 'West', 'North', 'South']
segments = ['Consumer', 'Corporate', 'Home Office']

df = pd.DataFrame({
    'Order_Date': pd.date_range(start='2022-01-01', periods=n, freq='D').strftime('%Y-%m-%d'),
    'Category': np.random.choice(categories, n),
    'Sub_Category': np.random.choice(sub_categories, n),
    'Region': np.random.choice(regions, n),
    'Segment': np.random.choice(segments, n),
    'Sales': np.round(np.random.uniform(50, 5000, n), 2),
    'Profit': np.round(np.random.uniform(-200, 1000, n), 2),
    'Quantity': np.random.randint(1, 10, n)
})

# Save it as CSV
df.to_csv('superstore.csv', index=False)
print("Dataset created successfully!")

# Explore it
print("\nShape (rows, columns):", df.shape)
print("\nColumn names:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
print("\nBasic statistics:")
print(df.describe())
print("\nMissing values:")
print(df.isnull().sum())