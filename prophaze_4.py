# import pandas as pd
# from sklearn.ensemble import IsolationForest

# # Load your dataset into a DataFrame
# # df = pd.read_csv('your_dataset.csv')
# df = pd.read_csv(r"C:\Users\John\Downloads\dataset.csv")
# # Choose features for anomaly detection
# features = ['timestamp', 'status']

# # Initialize the Isolation Forest model
# model = IsolationForest(contamination=0.05)  # Adjust contamination based on your data

# # Train the model on your data
# model.fit(df[features])

# # Predict anomalies (1 for normal, -1 for anomaly)
# predictions = model.predict(df[features])

# # Add predictions as a new column in the DataFrame
# df['anomaly_prediction'] = predictions


# ________________________________________________________________#

# import numpy as np
# import pandas as pd
# import seaborn as sns
# from sklearn.ensemble import IsolationForest
# df = pd.read_csv(r"C:\Users\John\Downloads\dataset_final.csv")
# random_state = np.random.RandomState(42)
# model=IsolationForest(n_estimators=100,max_samples='auto',contamination=float(0.2),random_state=random_state)

# model.fit(df[['block2']])

# print(model.get_params())

# df['block1'] = model.decision_function(df[['block2']])

# df['anomaly_score'] = model.predict(df[['block2']])

# df[df['anomaly_score']==-1].head()

# accuracy = 100*list(df['anomaly_score']).count(-1)/(anomaly_count)
# print("Accuracy of the model:", accuracy)

# ----------------------------------------#

import pandas as pd
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt

# Load your dataset into a DataFrame
# df = pd.read_csv('your_dataset.csv')
df = pd.read_csv(r"C:\Users\John\Downloads\dataset_final.csv")
# Choose the specific column for anomaly detection
column_to_detect = 'block'  # Replace with the actual column name

# Reshape the column to a 2D array (required format for Isolation Forest)
data_to_detect = df[column_to_detect].values.reshape(-1, 1)

# Initialize the Isolation Forest model
model = IsolationForest(contamination=0.05)  # Adjust contamination based on your data

# Train the model on the data
model.fit(data_to_detect)

# Predict anomalies (1 for normal, -1 for anomaly)
anomaly_predictions = model.predict(data_to_detect)
print(anomaly_predictions)
# Add predictions as a new column in the DataFrame
df['anomaly_prediction'] = anomaly_predictions

# Visualize anomalies
plt.scatter(range(len(df)), df[column_to_detect], c=df['anomaly_prediction'], cmap='viridis')
plt.title("Anomaly Detection using Isolation Forest")
plt.xlabel("Data Point Index")
plt.ylabel(column_to_detect)
df['anomaly_prediction'].to_csv("xyz.csv")
# plt.show()
# print(df['anomaly_prediction'])