# parse http user agent
# from device_detector import DeviceDetector
# import pandas as pd
# df = pd.read_csv(r'C:\Users\John\.vscode\data_07_03_2024.csv')
# print(df)
# is_bot = []
# # device_name = []
# os_name = []
# os_version = []
# engine = []
# # device_brand_name = []
# device_brand = []
# device_model = []
# device_type = []
# for i in df['http_user_agent']:
# # ua = 'Mozilla/5.0 (Linux; Android 4.3; C5502 Build/10.4.1.B.0.101) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/33.0.1750.136 Mobile Safari/537.36'
# # Parse UA string and load data to dict of 'os', 'client', 'device' keys
#     try:
#         device = DeviceDetector(i).parse()
#     except:
#         print('NA')
# # Use helper methods to extract data by attribute
# # device.is_bot()      # >>> False
#     # print(device.is_bot())
#     is_bot.append(device.is_bot())
#     os_name.append(device.os_name())
#     os_version.append(device.os_version())
#     engine.append(device.engine())
#     device_brand.append(device.device_brand())
#     device_model.append(device.device_model())
#     device_type.append(device.device_type())
# df['Is Bot'] = is_bot
# df['OS Name'] = os_name
# df['OS Version'] = os_version
# df['Engine'] = engine
# df['Device Brand'] = device_brand
# df['Device Model'] = device_model
# df['Device Type'] = device_type
# df.to_csv('useragent_device_info_07_03_2024.csv')
# print(df)
# device.os_name()     # >>> Android
# device.os_version()  # >>> 4.3
# device.engine()      # >>> WebKit

# device.device_brand_name()  # >>> Sony
# device.device_brand()       # >>> SO
# device.device_model()       # >>> Xperia ZR
# device.device_type() 


# Making plot
# import matplotlib.pyplot as plt
# from datetime import datetime, timedelta
# import pandas as pd
# from datetime import datetime

# timestamps = [
#     "2024-02-09T23:37:59.001Z",
#     "2024-02-09T23:37:59.556Z",
#     "2024-02-09T23:37:59.556Z",
#     "2024-02-09T23:37:59.556Z",
#     "2024-02-09T23:37:59.001Z",
#     "2024-02-09T23:37:59.502Z",
#     "2024-02-09T23:37:59.001Z"
# ]

# # Convert each timestamp string to a datetime object
# datetime_objects = [datetime.fromisoformat(timestamp.replace('Z', '+00:00')) for timestamp in timestamps]

# # Print the datetime objects
# for dt_obj in datetime_objects:
#     print(dt_obj)


# df = pd.read_csv(r'C:\Users\John\.vscode\data_07_03_2024.csv')


# # Sample data
# boolean_values = [True, True, False, True, False, True, True]
# timestamps = datetime_objects

# # Generate timestamps (assuming 1-hour intervals for this example)
# start_time = datetime.now()
# for i in range(len(boolean_values)):
#     timestamps.append(start_time + timedelta(hours=i))

# # Plot the graph
# plt.plot(timestamps, boolean_values, marker='o', linestyle='-', color='b')
# plt.title('Boolean Values over Time')
# plt.xlabel('Timestamp')
# plt.ylabel('Boolean Value')
# plt.xticks(rotation=45)
# plt.show()



# import matplotlib.pyplot as plt
# from datetime import datetime

# timestamps = [
#     "2024-02-09T23:37:59.001Z",
#     "2024-02-09T23:37:59.556Z",
#     "2024-02-09T23:37:59.556Z",
#     "2024-02-09T23:37:59.556Z",
#     "2024-02-09T23:37:59.001Z",
#     "2024-02-09T23:37:59.502Z",
#     "2024-02-09T23:37:59.001Z"
# ]

# boolean_values = [True, True, False, True, False, True, True]

# # Convert timestamps to datetime objects
# datetime_objects = [datetime.fromisoformat(timestamp.replace('Z', '+00:00')) for timestamp in timestamps]

# # Plot the graph
# plt.plot(datetime_objects, boolean_values, marker='o', linestyle='-', color='b')
# plt.title('Boolean Values over Time')
# plt.xlabel('Timestamp')
# plt.ylabel('Boolean Value')
# plt.xticks(rotation=45)
# plt.show()


# Create Bar Graph

import matplotlib.pyplot as plt
import pandas as pd



df = pd.read_csv(r'C:\Users\John\.vscode\data_07_03_2024.csv')
status_codes = df['Status Code']
# status_codes_200 = {}
# data = df['Status Code']

# print(status_codes.value_counts())
da = status_codes.value_counts()
print(da)

# print(data)
# print(frq_count)

count = da 
# Sample data
# status_codes = [200, 404, 500, 302, 403]
# count = [150, 30, 10, 50, 5]
bar_width = 0.8
# Define colors for each status code
colors = ['green', 'red', 'blue', 'orange', 'purple']

# # Plot the bar graph with different colors
# plt.bar(status_codes, count, width = bar_width)
# plt.title('HTTP Status Codes Distribution')
# plt.xlabel('Status Codes')
# plt.ylabel('Count')
# plt.grid(axis='y',linestyle = '--',alpha = 0.7)
# plt.show()

# Final Stauts Code graph 
# from collections import Counter

# Assuming you have a frequency count for each unique element
# frequency_count = Counter(status_codes)

# # Extract elements and counts
# elements, counts = zip(*frequency_count.items())

# # Create a bar graph
# plt.bar(elements, counts,width= 34 ,color=colors)

# # Add labels and title
# plt.title('Frequency Distribution Status Code')
# plt.xlabel('Values')
# plt.ylabel('Frequency')
# plt.grid(axis='y',linestyle = '--',alpha = 0.7)
# # Show the plot
# plt.show()


# length Requests
# print(df['request'].unique())
# for i in df['request'].unique():
#     print(i)

# # Split url from request 
data = df['request']
http_version = []
splited_data = []
for i in data:
    try:
        # print(i.split()[1])
        http_version.append(i.split()[-1])
        # print(i.split()[-1])
        splited_data.append(i.split()[1])
    except:
        print('NA')


df_1 = pd.DataFrame({"URL":splited_data,"HTTP Version":http_version})
# print(df_1)
# df_1.to_csv("Splited_request_with_http_version_07_03_2024.csv")


import pandas as pd
from collections import Counter

# # Sample data with repeated elements
# # data = [200, 201, 200, 202, 201, 200, 201, 202, 200, 203, 204, 201]
# data = df_1['URL']

# # Use Counter to count the occurrences of each element
# element_counts = Counter(data)

# # Create a DataFrame from the Counter object
# df_5 = pd.DataFrame(list(element_counts.items()), columns=['Element', 'Count'])

# # Print the DataFrame
# df_5.to_csv('no_of_requestswith_counts_07_03_2024.csv')
# print(df_5)

# frequency of city 
# print(df['City'])

# data = df['City']

# Use Counter to count the occurrences of each element
# element_counts = Counter(data)

# Create a DataFrame from the Counter object
# df_5 = pd.DataFrame(list(element_counts.items()), columns=['Element', 'Count'])

# Print the DataFrame
# df_5.to_csv('no_of_cities_with_counts_07_03_2024.csv')
# print(df_5)

# Frequency of IP
# data = df['Remote Address']

# Use Counter to count the occurrences of each element
# element_counts = Counter(data)

# Create a DataFrame from the Counter object
# df_5 = pd.DataFrame(list(element_counts.items()), columns=['Element', 'Count'])

# Print the DataFrame
# df_5.to_csv('no_of_remoteaddress_with_counts_07_03_2024.csv')
# print(df_5)

# Frequency of Counrty 
# data = df['Country']

# Use Counter to count the occurrences of each element
# element_counts = Counter(data)

# Create a DataFrame from the Counter object
# df_5 = pd.DataFrame(list(element_counts.items()), columns=['Element', 'Count'])

# Print the DataFrame
# df_5.to_csv('no_of_countries_with_counts_07_03_2024.csv')
# print(df_5)

# Split HTTP versions 
# data = df_1['HTTP Version']

# # Use Counter to count the occurrences of each element
# element_counts = Counter(data)

# # Create a DataFrame from the Counter object
# df_5 = pd.DataFrame(list(element_counts.items()), columns=['Element', 'Count'])

# # Print the DataFrame
# df_5.to_csv('no_of_http_version_with_counts_07_03_2024.csv')
# print(df_5)

# Frequency of user agent   
# print(df['http_user_agent'])

# data = df['http_user_agent']

# Use Counter to count the occurrences of each element
# element_counts = Counter(data)

# Create a DataFrame from the Counter object
# df_5 = pd.DataFrame(list(element_counts.items()), columns=['Element', 'Count'])

# Print the DataFrame
# df_5.to_csv('no_of_http_user_Agent_with_counts_07_03_2024.csv')
# print(df_5)
