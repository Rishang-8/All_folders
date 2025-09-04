import pandas as pd
# from sklearn.svm import OneClassSVM
# import matplotlib.pyplot as plt

df = pd.read_csv(r'C:\Users\John\Downloads\New_data_set.csv')

# feature_to_detect = 'block'
# data_to_detect = df[feature_to_detect].values.reshape(-1, 1)

# model = OneClassSVM(nu=0.05)
# model.fit(data_to_detect)

# anomaly_predictions = model.predict(data_to_detect)

# df['anomaly_prediction'] = anomaly_predictions
# plt.scatter(range(len(df)), df[feature_to_detect], c=df['anomaly_prediction'], cmap='viridis')
# plt.title("Anomaly Detection using One-Class SVM")
# plt.xlabel("Data Point Index")
# plt.ylabel('Bot/ No Bot')
# plt.show()


import matplotlib.pyplot as plt
import numpy as np

# request_methods = [
#     "GET", "GET", "POST", "GET", "POST", "GET", "GET", "GET",
#     "POST", "GET", "GET", "GET", "GET", "GET", "GET", "GET",
#     "GET", "GET", "POST", "POST", "HEAD", "HEAD"
# ]

request_methods = df['Response Type']

# # Count the occurrences of GET and POST requests
# get_count = request_methods.count("GET")
# post_count = request_methods.count("POST")
# connect_count = request_methods.count("CONNECT")

# methods = ["GET", "POST","CONNECT"]
# counts = [get_count, post_count,connect_count]

# # Create a bar plot
# plt.bar(methods, counts, color=['blue', 'green','orange'])
# plt.xlabel('Request Method')
# plt.ylabel('Count')
# plt.title('Number of Connect,GET and POST Requests')
# plt.show()


# import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file into a DataFrame
# df = pd.read_csv('data.csv')

# Count the occurrences of each request method
method_counts = df['Response Type'].value_counts()

# Create a histogram
plt.bar(method_counts.index, method_counts.values, color=['blue', 'green','Orange'])
plt.xlabel('Request Method')
plt.ylabel('Count')
plt.title('Histogram of Request Methods')
plt.show()
