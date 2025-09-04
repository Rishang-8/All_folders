from datetime import datetime
from user_agents import parse
import pandas as pd
import numpy as np
# import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv(r"C:\Users\John\Downloads\dataset_final.csv")
print(df['http_referrer'].values)

# Load data into a DataFrame
# data = pd.read_csv('time_series_data.csv')

# Convert the date column to datetime format and set it as the index
df['timestamp'] = pd.to_datetime(df['timestamp'])
# df.set_index('timestamp', inplace=True)




# plt.scatter(df['request'], df['http_user_agent'])
# plt.xlabel('Feature 1')
# plt.ylabel('Feature 2')
# plt.title('Scatter Plot of Feature 1 vs. Feature 2')
# plt.show()

# Create a histogram
# sns.histplot(df['request'], bins=20)
# plt.xlabel('Feature 1')
# plt.ylabel('Frequency')
# plt.title('Histogram of Feature 1')
# plt.show()

# print(df['timestamp'])
# Sample list of request timestamps
# timestamps = [
#     "2023-08-15 23:59:58.164000+05:30",
#     "2023-08-15 23:59:36.162000+05:30",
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
#     "2023-08-15 23:58:09.153000+05:30",
#     "2023-08-15 23:58:08.152000+05:30",
#     "2023-08-15 23:56:40.459000+05:30",
#     "2023-08-15 23:56:07.143000+05:30",
#     "2023-08-15 23:56:02.456000+05:30",
#     "2023-08-15 23:55:58.455000+05:30",
#     "2023-08-15 23:55:51.454000+05:30",
#     "2023-08-15 23:55:41.453000+05:30",
#     "2023-08-15 23:55:14.137000+05:30",
#     "2023-08-15 23:54:59.136000+05:30",
#     "2023-08-15 23:54:55.135000+05:30",
#     "2023-08-15 23:54:52.134000+05:30",
    # ... (other timestamps)
# ]
# timestamps = df['timestamp']
# Convert timestamps to datetime objects
# datetime_objects = [datetime.strptime(ts, "%Y-%m-%d %H:%M:%S.%f%z") for ts in timestamps]

# Group timestamps by minute and count the number of timestamps in each group
# requests_per_minute = {}
# for dt in datetime_objects:
#     minute_key = dt.replace(second=0, microsecond=0)  # Group by minute
#     if minute_key in requests_per_minute:
#         requests_per_minute[minute_key] += 1
#     else:
#         requests_per_minute[minute_key] = 1

# Print the results
# for minute, count in requests_per_minute.items():
#     print(f"{minute}: {count} requests")
