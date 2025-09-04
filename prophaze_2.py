import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file into a DataFrame
# df = pd.read_csv('data.csv')
df = pd.read_csv(r'C:\Users\John\Downloads\New_data_set.csv')

# import pandas as pd

# # Load your data
# data = pd.read_csv('your_data.csv')

# Convert timestamp to datetime format
df['timestamp'] = pd.to_datetime(df['timestamp'])
plt.figure(figsize=(10, 6))
plt.plot(df['timestamp'], df['request'], label='Requests')
plt.plot(df['timestamp'], df['status'], label='Status')
plt.xlabel('Timestamp')
plt.ylabel('Count')
plt.title('Requests and Status Over Time')
plt.legend()
plt.xticks(rotation=45)
plt.show()

