
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

df = pd.read_csv(r'C:\Users\John\Downloads\dataset_final.csv')

feature = 'block'
data_for_clustering = df[feature].values.reshape(-1, 1)
num_clusters = 3

model = KMeans(n_clusters=num_clusters)

cluster_labels = model.fit_predict(data_for_clustering)

df['cluster'] = cluster_labels
plt.scatter(range(len(df)), df[feature], c=df['cluster'], cmap='viridis')
plt.title("K-Means Clustering with Single Feature")
plt.xlabel("Data Point Index")
plt.ylabel('Bot/ No Bot')
plt.show()
