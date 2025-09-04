import matplotlib.pyplot as plt
from datetime import datetime
import pandas as pd
import pytz

# Sample data and timestamps
data = pd.read_csv(r'C:\Users\John\Downloads\dataset_2.csv')

# data = [200, 200, 200, 200, 205, 200, 205, 200, 201, 200, 200, 201]
# timestamps = [
#     "2023-08-15 23:59:58.164000+05:30",
#     "2023-08-15 23:59:36.162000+05:30",
#     "2023-08-15 23:59:36.162000+05:30",
#     "2023-08-15 23:59:21.160000+05:30",
#     "2023-08-15 23:59:20.476000+05:30",
#     "2023-08-15 23:59:18.475000+05:30",
#     "2023-08-15 23:59:18.159000+05:30",
#     "2023-08-15 23:59:15.475000+05:30",
#     "2023-08-15 23:59:15.159000+05:30",
#     "2023-08-15 23:59:07.473000+05:30",
#     "2023-08-15 23:58:58.471000+05:30",
#     "2023-08-15 23:58:21.469000+05:30",
# ]

# # Convert timestamps to datetime objects
# timestamps = [datetime.strptime(ts, "%Y-%m-%d %H:%M:%S.%f%z") for ts in timestamps]

# # Extract time and data for plotting
# times = [ts.timestamp() for ts in timestamps]  # Convert to Unix timestamp
# values = data
times = data['timestamp']
values = data['status']
# Plotting
plt.plot(times, values, marker='o')
plt.xlabel('Timestamp')
plt.ylabel('Value')
plt.title('Status over Timestamp')
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()
