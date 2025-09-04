import pandas as pd

# Load your data into a DataFrame (replace this with your actual data loading code)
# Assuming your data has columns: timestamp, request, ip_address, referrer, status
# df = pd.read_csv('your_dataset.csv')
df = pd.read_csv(r"C:\Users\John\Downloads\dataset.csv")

# Count the total number of rows (requests) in the DataFrame
total_requests = len(df)

# Count requests per unique IP address
requests_per_ip = df['remote_addr'].value_counts()

# Count requests per unique referrer
requests_per_referrer = df['http_referrer'].value_counts()

print("Total number of requests:", total_requests)
print("Requests per IP address:\n", requests_per_ip)
print("Requests per referrer:\n", requests_per_referrer)


# -----------------------------------------------------------#

# import pandas as pd

# Load your data into a DataFrame
# df = pd.read_csv('your_dataset.csv')
df = pd.read_csv(r"C:\Users\John\Downloads\dataset_final.csv")

# Group by 'referrer' and count the number of requests
requests_per_referrer = df.groupby('http_referrer')['request'].count().reset_index()

# Rename the columns for clarity
requests_per_referrer.columns = ['http_referrer', 'request_count']

# Sort the results by request count in descending order
requests_per_referrer = requests_per_referrer.sort_values(by='request_count', ascending=False)

# Print the results
print("Number of requests per referrer:")
print(requests_per_referrer)




print("___________")

data = {
    'timestamp': [
        '2023-08-15 23:59:58.164000+05:30',
        '2023-08-15 23:59:36.162000+05:30',
        '2023-08-15 23:59:36.162000+05:30',
        '2023-08-15 23:59:21.160000+05:30',
        '2023-08-15 23:59:20.476000+05:30',
        '2023-08-15 23:59:18.475000+05:30'
    ],
    'value': [1, -1, 1, 1, 1, -1]
}

df = pd.DataFrame(data)
df['timestamp'] = pd.to_datetime(df['timestamp'])

