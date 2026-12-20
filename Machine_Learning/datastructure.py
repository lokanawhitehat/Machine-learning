import pandas as pd
import numpy as np

# Create sample data
data = {
    'Product_ID': [f'P{i:03}' for i in range(1, 21)],
    'Product_Name': [f'Product_{i}' for i in range(1, 21)],
    'Category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Books', 'Toys'], 20),
    'Price': np.round(np.random.uniform(10, 500, 20), 2),
    'Quantity_Sold': np.random.randint(50, 1000, 20),
    'Revenue': np.round(np.random.uniform(1000, 10000, 20), 2)
}
# Create DataFrame
retail_df = pd.DataFrame(data)

# Assuming retail_df is already created as per the previous code

# 1. Category Distribution
category_distribution = retail_df['Category'].value_counts()
print("1. Category Distribution:")
print(category_distribution)
print("\n")

# 2. Top Revenue Products
top_revenue_products = retail_df.nlargest(5, 'Revenue')[['Product_ID', 'Product_Name', 'Revenue']]
print("2. Top 5 Revenue Products:")
print(top_revenue_products)
print("\n")

# 3. Price Range Analysis
price_stats = retail_df['Price'].describe()
print("3. Price Range Analysis:")
print(price_stats)
print("\n")

# 4. Sales Volume vs. Revenue Analysis
retail_df['Revenue_per_Unit'] = retail_df['Revenue'] / retail_df['Quantity_Sold']
volume_vs_revenue = retail_df.sort_values('Revenue_per_Unit', ascending=False)[['Product_ID', 'Product_Name', 'Quantity_Sold', 'Revenue', 'Revenue_per_Unit']]
print("4. Sales Volume vs. Revenue Analysis:")
print(volume_vs_revenue.head())
import matplotlib.pyplot as plt

# Group by Category and sum the Revenue
category_revenue = retail_df.groupby('Category')['Revenue'].sum().sort_values(ascending=False)

# Create a bar plot
plt.figure(figsize=(10, 6))
category_revenue.plot(kind='bar')
plt.title('Total Revenue by Category')
plt.xlabel('Category')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
