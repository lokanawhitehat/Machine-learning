import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# Create sample retail product data
np.random.seed(42)

# Generate sample data
n_samples = 200
"""
Generates sample retail product data with random price, units sold, and rating.

The generated data is a dictionary with the following keys:
- 'price': A list of random prices between 10 and 1000.
- 'units_sold': A list of random units sold between 50 and 500.
- 'rating': A list of random ratings between 1 and 5.

The number of samples is determined by the `n_samples` variable.
"""
data = {
    'price': np.random.uniform(10, 1000, n_samples),
    'units_sold': np.random.uniform(50, 500, n_samples),
    'rating': np.random.uniform(1, 5, n_samples)
}

df = pd.DataFrame(data)

# Standardize the features
scaler = StandardScaler()
features_scaled = scaler.fit_transform(df)

# Apply K-means clustering
n_clusters = 4
kmeans = KMeans(n_clusters=n_clusters, random_state=42)
df['cluster'] = kmeans.fit_predict(features_scaled)

# Visualize the clusters
plt.figure(figsize=(10, 6))
scatter = plt.scatter(df['price'], df['units_sold'], 
                     c=df['cluster'], cmap='viridis')
#Adds a label to the x-axis of the plot, indicating that the x-axis represents the price of the products.
plt.xlabel('Price')
plt.ylabel('Units Sold')
plt.title('Product Clusters based on Price and Units Sold')
plt.colorbar(scatter, label='Cluster')

# Print cluster characteristics
print("\nCluster Characteristics:")
print(df.groupby('cluster').mean().round(2))

# Assign category labels based on characteristics
cluster_labels = {
    0: 'Premium Products',
    1: 'Budget Bestsellers',
    2: 'Mid-range Products',
    3: 'Luxury Items'
}

df['category'] = df['cluster'].map(cluster_labels)

# Display sample products from each cluster
print("\nSample Products from Each Category:")
for cluster in range(n_clusters):
    print(f"\n{cluster_labels[cluster]}:")
    print(df[df['cluster'] == cluster].head(3).round(2))

plt.show()
