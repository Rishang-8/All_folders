import pandas as pd
import numpy as np
from elasticsearch import Elasticsearch
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import matplotlib.pyplot as plt
from elasticsearch.helpers import scan



# host = "http://kib.kubewaf.com:9200/"
host = "https://es.kubewaf.com"      # update on 10-04-24

# username = "rishang"
username = "Rishang"                     # update on 10-04-24
# password = "8Hk61>jj#8O5"
password = "QRAUKmazzN8C631Mej9FYFpw49F" # update on 10-04-24


es = Elasticsearch(
    [host],
    http_auth=(username, password),
)

# resp = es.get(index="filebeat-*", id=2)
# print(resp['_source'])

# resp = es.index(index="filebeat-*", id=1, document='')  
# print(resp['result'])

# Working
# res = es.search(index='filebeat-*',body = {"from":0,"size":5,"query":{"match":{"Document":"timestamp"}}})
# print(res)

# index_name = "filebeat-*"
index_name = "filebeat-7.11.0-2024.06.27"

# Define your query to retrieve all documents (match all)
query = {"query": {"match_all": {}}}

# query = {
#         "query": {
#             "bool": {
#                 "must": [
#                     {
#                         "term": {
#                             domain_field: domain
#                         }
#                     }
#                 ],
#                 "filter": [
#                     {
#                         "range": {
#                             date_field: {
#                                 "gte": start_at,
#                                 "lte": end_at
#                             }
#                         }
#                     }
#                 ]
#             }
#         }
#     }

# Initialize the scroll
scroll = '5h'  # Specify the time window for how long the scroll will be kept alive

# Start the initial search with scroll
result = es.search(index=index_name, body=query, scroll=scroll, size=10000)  # Fetch 1000 documents per scroll
# print(result)

time_stamp = []
http_refer = []
method = []
req = []
http_user = []
remote_add = []
country = []
city = []
status_code = []
geo_ip_org = []


for i in result['hits']['hits']:
    # print(i['_source'])
    try:
        # print(['_source']['geoiporg'])
        geo_ip_org.append(['_source']['geoiporg'])
    except:
        geo_ip_org.append('NA')
    try:
        # print(i['_source']['geoipcity'])
        city.append(i['_source']['geoipcity'])
    except:
        city.append('NA')
    
    try:
        # print(i['_source']['status'])
        status_code.append(i['_source']['status'])
    except:
        status_code.append('NA')

    try:
        # print(i['_source']['geoipcode'])
        country.append(i['_source']['geoipcode'])
    except:
        country.append('NA')
    
    # print(i['_source']['@timestamp'])
    try:
        time_stamp.append(i['_source']['@timestamp'])
    except:
        time_stamp.append('NA')

    # print(i['_source']['http_referrer'])
    try:
        http_refer.append(i['_source']['http_referrer'])
    except:
        http_refer.append('NA')

    # print(i['_source']['method'])
    try:
        method.append(i['_source']['method'])
    except:
        method.append('NA')

    # print(i['_source']['request'])
    try:
        req.append(i['_source']['request'])
    except:
        req.append('NA')

    # print(i['_source']['http_user_agent'])
    try:
        http_user.append(i['_source']['http_user_agent'])
    except:
        http_user.append('NA')

    # print(i['_source']['remote_addr'])
    try:
        remote_add.append(i['_source']['remote_addr'])
    except:
        remote_add.append('NA')


    # print(i['_source']['@timestamp'])
    
df = pd.DataFrame({
                    # "Index Name":"filebeat-7.11.0-2024.06.27",
                    "timestamp" : time_stamp,
                    "Http_referrer": http_refer,
                    "Method":method,
                    "request":req,
                    "http_user_agent":http_user,
                    "Remote Address" : remote_add,
                    "Geoipcode":country,
                    "City":city,
                    "Status Code":status_code,
                    "Geo IP ORG":geo_ip_org,

})
# df.to_csv('data_28_06_2024_1.csv')

df_sorted = df.sort_values(by='Remote Address')
print(df)
df.to_csv("without_sorted.csv")
print(df_sorted)
df_sorted.to_csv("sorted.csv")

    # # Algo
#     # # Convert '@timestamp' to datetime object
# log = df
# log['timestamp'] = pd.to_datetime(log['timestamp'])

#     # Set the timestamp column as the DataFrame index
# log.set_index('timestamp', inplace=True)

#     # Define the time intervals
# intervals = ['1M', '1H', '1D', '7D']

# for interval in intervals:
#         print("interval-->",interval)
#         # Group the data by IP address and the current time interval
#         # groups = log.groupby([pd.Grouper(freq=interval), 'remote_addr']) # OG
        
#         groups = log.groupby([pd.Grouper(freq=interval), 'request'])

#         # Calculate the occurrence count for each IP address within the current time interval
#         occurrence_count = groups.size().reset_index(name='count')

#         # Prepare the data for LSTM
#         scaler = MinMaxScaler()
#         scaled_data = scaler.fit_transform(occurrence_count[['count']])

#         # Define the LSTM model
#         model = Sequential()
#         model.add(LSTM(64, input_shape=(1, 1))) # OG
        
        
#         model.add(Dense(1))   # OG
#         # model.add(Dense(32,activation = 'relu'))
#         # model.add(Dense(4))
    
#         # Compile the model
#         model.compile(optimizer='adam', loss='mean_squared_error') #OG
#         # Reshape the input data for LSTM (samples, time steps, features)
#         X = np.reshape(scaled_data, (scaled_data.shape[0], 1, 1)) #OG
#         # X = np.reshape(scaled_data, (scaled_data.shape[0], 2, 2))
#         y = scaled_data
        
#         model.fit(X, y, epochs=10, batch_size=1, verbose=2)

#         # Predict the anomalies using LSTM reconstruction error
#         predictions = model.predict(X)  
#         reconstruction_error = np.abs(predictions - y)
        
#         # Add the reconstruction error to the occurrence_count dataframe
#         try:
#             occurrence_count['reconstruction_error'] = reconstruction_error # OG
#         except:
#             print('NA')
        
#         # Set anomaly threshold
#         threshold = occurrence_count['reconstruction_error'].mean() + 3 * occurrence_count['reconstruction_error'].std()
        
#         # Detect anomalies based on the reconstruction error exceeding the threshold
#         anomalies = occurrence_count[occurrence_count['reconstruction_error'] > threshold]

#         # Print the detected anomalies for the current interval
#         print(f"Anomalies for {interval} interval:")
#         print(anomalies)
#         try:
#             if anomalies['count'].iloc[0] > 1000:
#                 print("User should be blocked")
#             else:
#                 print("No need to block")
#         except:
#             print('OK')
        
#     # Reset the index of the DataFrame after the loop
# log.reset_index(inplace=True)

