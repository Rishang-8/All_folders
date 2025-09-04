import pandas as pd
import matplotlib.pyplot as plt
# # data = {
# #     'timestamp': [
# #         '2023-08-15 23:59:58.164000+05:30',
# #         '2023-08-15 23:59:36.162000+05:30',
# #         '2023-08-15 23:59:36.162000+05:30',
# #         '2023-08-15 23:59:21.160000+05:30',
# #         '2023-08-15 23:59:20.476000+05:30',
# #         '2023-08-15 23:59:18.475000+05:30'
# #     ],
# #     'value': [1, -1, 1, 1, 1, -1]
# # }
df = pd.read_csv(r'C:\Users\John\Downloads\New_data_set.csv')
print(df.head(10))
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# # Sample data
# data = {
#     'timestamp': [
#         '2023-08-15 23:59:58.164000+05:30',
#         '2023-08-15 23:59:36.162000+05:30',
#         '2023-08-15 23:59:36.162000+05:30',
#         '2023-08-15 23:59:21.160000+05:30',
#         '2023-08-15 23:59:20.476000+05:30',
#         '2023-08-15 23:59:18.475000+05:30'
#     ],
#     'value': [1, -1, 1, 1, 1, -1]
# }

# df = pd.DataFrame(data)
df['timestamp'] = pd.to_datetime(df['timestamp'])

# Convert timestamp to numeric (for linear regression)
df['timestamp_numeric'] = pd.to_numeric(df['timestamp'])

# Fit linear regression model
# model = LinearRegression()
# model.fit(df['timestamp_numeric'].values.reshape(-1, 1), df['value'].values)

# # Create trend values based on the fitted model
# trend_values = model.predict(df['timestamp_numeric'].values.reshape(-1, 1))

# Plotting
# plt.figure(figsize=(10, 6))
# plt.plot(df['timestamp'], df['value'], marker='o', label='Original Data')
# plt.plot(df['timestamp'], trend_values, color='red', label='Trend Line')
# plt.xlabel('Timestamp')
# plt.ylabel('Value')
# plt.title('Data with Trend Line')
# plt.xticks(rotation=45)
# plt.legend()
# plt.grid(True)
# plt.show()


# ---------------------------- #
import pandas as pd

# Load your data
# data = pd.read_csv('your_data.csv')

# Convert timestamp to datetime format
# df['timestamp'] = pd.to_datetime(df['timestamp'])
# plt.figure(figsize=(10, 6))
# plt.plot(df['timestamp'], df['http_user_agent'], label='Response Type')
# plt.plot(df['timestamp'], df['status'], label='Bot/ Non Bot')
# plt.xlabel('Timestamp')
# plt.ylabel('Count')
# plt.title('Bot/Non,Bot and Response Type Over Time')
# plt.legend()
# plt.xticks(rotation=45)
# plt.show()

plt.plot(df['timestamp'], label='Response Type')
plt.plot(df['remote_addr'], label='Bot/ Non Bot')
plt.xlabel('Timestamp')
plt.ylabel('Count')
plt.title('Bot/Non,Bot and Response Type')
plt.legend()
plt.xticks(rotation=45)
plt.show()


# plt.figure(figsize=(10, 6))
# df['http_referrer'].value_counts().plot(kind='bar')
# plt.xlabel('HTTP Referer')
# plt.ylabel('Count')
# plt.title('Distribution of HTTP Referers')
# plt.xticks(rotation=45)
# plt.show()