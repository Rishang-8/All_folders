import requests
import numpy as np
import pandas as pd
from elasticsearch import Elasticsearch
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import matplotlib.pyplot as plt

df = pd.read_csv(r'C:\Users\John\.vscode\data_16_01_2024.csv')
# print(df['request'])

time_stamp = []
new_request_url_data = []
for i in df['@timestamp']:
    time_stamp.append(i)

print(len(time_stamp))
for i in df['request']:
    # if i is not None:
    #     try:
    #         print(i.split()[1])
    #         new_request_url_data.append(i.split()[1])
    #         # version.append(i.split('/')[-1])
    #         # method.append(i.split('/')[0])
    #         # url.append(i.split('/')[1])
    #     except NameError:
    #         print("Exception")
    #         new_request_url_data.append('NA')
    # else:
    #     new_request_url_data.append('NA')
    if i is not None:
        try:
            # print(i.split()[1])
            new_request_url_data.append(i.split()[1])
        except:
            # print('NA')
            new_request_url_data.append('NA')
        # print("Exception")
        # version.append('NA')
        # method.append('NA')
        # url.append('NA')

df_2 = pd.DataFrame({
                        "timestamp":time_stamp,
                        "URL":new_request_url_data,
})
df_2.to_csv('separated_url.csv')
print(len(df_2))
# for i in df_2['URL']:
#     response = requests.get(i)
#     print(i)


# # url = 'GET /wp-content/uploads/2021/03/prophaze-logo-2.png HTTP/1.1'
# url = 'https://www.example.com'
# response = requests.get(url)

# # Fetching URL
# print("URL:", response.url)

# # Fetching Method (GET in this case)
# print("Method:", response.request.method)

# # Fetching HTTP Version (HTTP/1.1 in this case)
# print("HTTP Version:", response.raw.version)


# import parse_requests

# http_request = (
#     "GET /wp-content/plugins/elementor-pro/assets/lib/smartmenus/"
#     "jquery.smartmenus.min.js HTTP/1.1\r\nHost: example.com\r\n"
#     "User-Agent: Mozilla/5.0\r\nAccept: */*\r\n\r\n"
# )

# parsed_request = parse_requests(http_request)

# print("Method:", parsed_request.method)
# print("Path:", parsed_request.path)
# print("HTTP Version:", parsed_request.version)

# # Accessing headers
# print("Headers:")
# for header_name, header_value in parsed_request.headers.items():
#     print(f"{header_name}: {header_value}")

import pandas as pd
# from elasticsearch import Elasticsearch
# from sklearn.preprocessing import MinMaxScaler
# from tensorflow.keras.models import Sequential
# from tensorflow.keras.layers import LSTM, Dense
# import matplotlib.pyplot as plt
# import numpy as np
# version = []
# method = []
# url = []

# df_1 = pd.DataFrame({
#                         'Method':method,
#                         # 'URL':url,
#                         'Version':version
# })
# df_1.to_csv('version_method_url.csv')
# print(df_1)
# url = 'POST /wp-cron.php?doing_wp_cron=1692124174.1254529953002929687500 HTTP/1.1'
# print(url.split('/')[0])
# print(url.split('/')[-1])
# print(url.split('/')[1])




# version_1 = []
# method = []
# url = []
# timestamp = []
# print(df)
# for i in df['@timestamp']:
#     try:
#         timestamp.append(i)
#     except:
#         timestamp.append('NA')
# for i in df['request']:
#     try:
#         version_1.append(i.split()[-1])
#     except:
#         version_1.append('NA')
#     # print(i.split()[-1])
# # print(df['request'].split()[-1])
# for i in df['method']:
#     # print(i)
#     try:
#         method.append(i)
#     except:
#         method.append('NA')
# for i in df['http_referrer']:
#     # print(i)
#     try:
#         url.append(i)    
#     except:
#         url.append('NA')
# print(len(version_1))
# print(len(method))
# print(len(url))
# df_1 = pd.DataFrame({
#     'timestamp':timestamp,
#     'Version':version_1,
#     'Method':method,
#     'URL':url
# })
# df_1.to_csv('version_method_url_16_01_2024.csv')
# print(df_1)

#     # # Algo
    # Convert '@timestamp' to datetime object
log = df_2
log['timestamp'] = pd.to_datetime(log['timestamp'])

    # Set the timestamp column as the DataFrame index
log.set_index('timestamp', inplace=True)

    # Define the time intervals
intervals = ['1M', '1H', '1D', '7D']

for interval in intervals:
    print("interval-->",interval)
    # Group the data by IP address and the current time interval
    # groups = log.groupby([pd.Grouper(freq=interval), 'remote_addr']) # OG
        
    # groups = log.groupby([pd.Grouper(freq=interval), 'request'])  # OG
    groups = log.groupby([pd.Grouper(freq=interval), 'URL'])

        # Calculate the occurrence count for each IP address within the current time interval
    occurrence_count = groups.size().reset_index(name='count')

        # Prepare the data for LSTM
    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(occurrence_count[['count']])

        # Define the LSTM model
    model = Sequential()
    model.add(LSTM(64, input_shape=(1, 1))) # OG
        
        
    model.add(Dense(1))   # OG
        # model.add(Dense(32,activation = 'relu'))
        # model.add(Dense(4))
    
        # Compile the model
    model.compile(optimizer='adam', loss='mean_squared_error') #OG
        # Reshape the input data for LSTM (samples, time steps, features)
    X = np.reshape(scaled_data, (scaled_data.shape[0], 1, 1)) #OG
        # X = np.reshape(scaled_data, (scaled_data.shape[0], 2, 2))
    y = scaled_data
        
    model.fit(X, y, epochs=10, batch_size=1, verbose=2)

        # Predict the anomalies using LSTM reconstruction error
    predictions = model.predict(X)  
    reconstruction_error = np.abs(predictions - y)
        
        # Add the reconstruction error to the occurrence_count dataframe
    try:
            occurrence_count['reconstruction_error'] = reconstruction_error # OG
    except:
        print('NA')
        
        # Set anomaly threshold
    threshold = occurrence_count['reconstruction_error'].mean() + 3 * occurrence_count['reconstruction_error'].std()
        
        # Detect anomalies based on the reconstruction error exceeding the threshold
    anomalies = occurrence_count[occurrence_count['reconstruction_error'] > threshold]

        # Print the detected anomalies for the current interval
    print(f"Anomalies for {interval} interval:")
    print(anomalies)
    try:
        if anomalies['count'].iloc[0] > 1000:
            print("User should be blocked")
        else:
            print("No need to block")
    except:
        print('OK')
        
    # Reset the index of the DataFrame after the loop
log.reset_index(inplace=True)