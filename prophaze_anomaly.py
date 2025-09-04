import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

# Sample data and timestamps
data = [200, 200, 200, 200, 205, 200, 205, 200, 201, 200, 200, 201]
timestamps = [
    "2023-08-15 23:59:58.164000+05:30",
    "2023-08-15 23:59:36.162000+05:30",
    "2023-08-15 23:59:36.162000+05:30",
    "2023-08-15 23:59:21.160000+05:30",
    "2023-08-15 23:59:20.476000+05:30",
    "2023-08-15 23:59:18.475000+05:30",
    "2023-08-15 23:59:18.159000+05:30",
    "2023-08-15 23:59:15.475000+05:30",
    "2023-08-15 23:59:15.159000+05:30",
    "2023-08-15 23:59:07.473000+05:30",
    "2023-08-15 23:58:58.471000+05:30",
    "2023-08-15 23:58:21.469000+05:30",
]

# Convert timestamps to datetime objects
timestamps = [datetime.strptime(ts, "%Y-%m-%d %H:%M:%S.%f%z") for ts in timestamps]

# Extract time and data for anomaly detection
values = np.array(data)

# Calculate the mean and standard deviation of the data
mean = np.mean(values)
std_dev = np.std(values)

# Calculate the Z-Scores for each data point
z_scores = (values - mean) / std_dev

# Define a threshold for anomaly detection (for example, z_score_threshold = 2.5)
z_score_threshold = 2.5

# Identify anomalies based on the threshold
anomalies = np.where(np.abs(z_scores) > z_score_threshold)[0]

# Convert timestamps to seconds from the first timestamp
time_seconds = [(ts - timestamps[0]).total_seconds() for ts in timestamps]

# Visualize the data and anomalies using a scatter plot
plt.scatter(time_seconds, values, marker='o', color='b', label='Normal')
plt.scatter(np.array(time_seconds)[anomalies], values[anomalies], marker='x', color='r', label='Anomaly')
plt.xlabel('Time (seconds)')
plt.ylabel('Value')
plt.title('Anomaly Detection Using Z-Score')
plt.xticks(rotation=45)
plt.legend()

plt.show()
