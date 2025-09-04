import pandas as pd
from datetime import datetime
df = pd.read_csv(r'C:\Users\John\.vscode\data_16_01_2024.csv')
print(df)

timestamp_str = "2023-12-21T23:50:49.241Z"
timestamp = datetime.fromisoformat(timestamp_str[:-1])  # Removing 'Z' and parsing

# Format the datetime object as a string
formatted_time = timestamp.strftime("%Y-%m-%d %H:%M:%S.%f")

print("Formatted time:", formatted_time)

timestamp_str = "2023-12-21T23:51:17.627Z"
timestamp = datetime.fromisoformat(timestamp_str[:-1])  # Removing 'Z' and parsing

# Format the datetime object as a string
formatted_time = timestamp.strftime("%Y-%m-%d %H:%M:%S.%f")

print("Formatted time:", formatted_time)

from datetime import datetime

# Original timestamp
timestamp_str1 = "2023-12-21T23:50:49.241Z"
timestamp1 = datetime.fromisoformat(timestamp_str1[:-1])  # Removing 'Z' and parsing

# Another timestamp for comparison
timestamp_str2 = "2023-12-21T23:51:17.627Z"
timestamp2 = datetime.fromisoformat(timestamp_str2[:-1])  # Removing 'Z' and parsing

# Calculate the time difference
time_difference = timestamp2 - timestamp1

print("Time difference:", time_difference)


# Get method frequency post,get,put
import matplotlib.pyplot as plt
from collections import Counter

# List of HTTP request methods
# http_methods = ["GET", "POST", "POST", "GET", "POST", "GET", "GET", "GET", "POST", "GET",
#                 "GET", "POST", "GET", "POST", "GET", "GET", "GET", "POST", "POST", "GET",
#                 "GET", "GET", "POST", "GET", "GET", "GET", "GET", "POST", "POST", "GET",
#                 "POST", "GET", "GET", "GET", "GET", "POST", "GET", "POST", "GET"]

# Calculate frequency of each method
http_methods = df['method']
method_frequency = Counter(http_methods)
# method_frequency = Counter(df['method'])

# Create a bar chart
methods = method_frequency.keys()
frequencies = method_frequency.values()

plt.bar(methods, frequencies)
plt.xlabel('HTTP Methods')
plt.ylabel('Frequency')
plt.title('HTTP Request Methods Frequency')
plt.legend()
plt.show()


# Calculate of status code #
import matplotlib.pyplot as plt
from collections import Counter

# List of HTTP request methods
# http_methods = ["GET", "POST", "POST", "GET", "POST", "GET", "GET", "GET", "POST", "GET",
#                 "GET", "POST", "GET", "POST", "GET", "GET", "GET", "POST", "POST", "GET",
#                 "GET", "GET", "POST", "GET", "GET", "GET", "GET", "POST", "POST", "GET",
#                 "POST", "GET", "GET", "GET", "GET", "POST", "GET", "POST", "GET"]

# Calculate frequency of each method
http_methods = df['status']
method_frequency = Counter(http_methods)
# method_frequency = Counter(df['method'])

# Create a bar chart
methods = method_frequency.keys()
frequencies = method_frequency.values()

plt.bar(methods, frequencies)
plt.xlabel('Frequency')
plt.ylabel('')
plt.title('Status codes detected by the waf')
plt.legend()
plt.show()
