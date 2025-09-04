# import pandas as pd
# import matplotlib.pyplot as plt

# # Load the data into a pandas DataFrame
# # data = pd.read_csv('your_dataset.csv')


# import pandas as pd
# import matplotlib.pyplot as plt

# # Load the data into a pandas DataFrame
# data = df

# # Convert the timestamp column to datetime format
# data['timestamp'] = pd.to_datetime(data['timestamp'])

# # Temporal analysis
# data['date'] = data['timestamp'].dt.date
# data['hour'] = data['timestamp'].dt.hour
# data['day_of_week'] = data['timestamp'].dt.day_name()

# # Plot requests over time
# plt.figure(figsize=(12, 6))
# data.groupby('date').size().plot(kind='line')
# plt.title('Requests Over Time')
# plt.xlabel('Date')
# plt.ylabel('Request Count')
# plt.xticks(rotation=45)
# plt.show()

# # Request analysis
# request_counts = df['Request Type'].value_counts()
# top_requests = request_counts.head(10)

# # Plot distribution of request types
# plt.figure(figsize=(10, 6))
# top_requests.plot(kind='bar')
# plt.title('Top Request Types')
# plt.xlabel('Request Type')
# plt.ylabel('Count')
# plt.xticks(rotation=45)
# plt.show()

# # Day of week analysis
# day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
# day_counts = data['day_of_week'].value_counts().loc[day_order]

# # Plot requests by day of week
# plt.figure(figsize=(8, 5))
# day_counts.plot(kind='bar')
# plt.title('Requests by Day of Week')
# plt.xlabel('Day of Week')
# plt.ylabel('Request Count')
# plt.xticks(rotation=45)
# plt.show()


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# Load the data into a DataFrame
df = pd.read_csv(r'C:\Users\John\Downloads\New_data_set.csv')
data = df
# Display the first few rows of the dataset
print(data.head())

# Get basic statistics of the numerical columns
print(data.describe())

# # Check for missing values
# print(data.isnull().sum())

# # Drop rows with missing values
# data_cleaned = data.dropna()

# # Convert date columns to datetime format if applicable
# data_cleaned['order_date'] = pd.to_datetime(data_cleaned['timestamp'])

# # Create additional features if needed (e.g., year, month, day)
# data_cleaned['order_year'] = data_cleaned['order_date'].dt.year
# data_cleaned['order_month'] = data_cleaned['order_date'].dt.month

# # Visualize order distribution by month
# plt.figure(figsize=(10, 6))
# sns.countplot(x='order_month', data=data_cleaned)
# plt.title('Monthly Order Distribution')
# plt.xlabel('Month')
# plt.ylabel('Number of Orders')
# plt.show()

# # Visualize order amount distribution
# plt.figure(figsize=(10, 6))
# sns.histplot(data=data_cleaned, x='order_amount', bins=20)
# plt.title('Order Amount Distribution')
# plt.xlabel('Order Amount')
# plt.ylabel('Frequency')
# plt.show()
