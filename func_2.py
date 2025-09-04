# import pandas as pd
# from elasticsearch import Elasticsearch

# host = "http://13.232.255.127:9200"

# username = "rishang"
# password = "DMrs@007"

# def create_connection(host,username,password):
#     try:
#         es = Elasticsearch([host],http_auth=(username, password),)
#         print('Connection : ',es.ping())
#         fetch_data_from_elastic_search(index_name,query,size)
#     except:
#         print('Please check Credentials')


# def fetch_data_from_elastic_search(index_name,query,size):
    
#     # Initialize the scroll
#     scroll = '1m'  # Specify the time window for how long the scroll will be kept alive

#     es = Elasticsearch([host],http_auth=(username, password),)
    
#     # scroll_results = es.scroll(scroll_id=scroll, scroll='1m')
#     result = es.search(index=index_name, body=query, scroll=scroll, size=size)  # Fetch 1000 documents per scroll
    
    
    
#     # print(scroll_results)
#     req = []
#     timest = []
#     method = []
#     http_user_agent = []
#     time_local = []
#     up_stream_address = []
#     http_referrer = []
#     # for i in result['hits']['hits']:
#     #     document = i['_source']
#     #     # print(i)
#     #     try:
#     #         # print(i['_source']['request'])
#     #         req.append(i['_source']['request'])
#     #         timest.append(i['_source']['@timestamp'])
#     #         http_user_agent.append(i['_source']['http_user_agent'])
#     #         method.append(i['_source']['method'])
#     #         time_local.append(i['_source']['time_local'])
#     #         # req.append(i['_source']['request'])
#     #         # req.append(i['_source']['request'])
#     #         # req.append(i['_source']['request'])

#     #         # timest.append
#     #         # logs_data.append(i['_source']['@timestamp'])

#     #     except:
#     #         print('NA')
        
#     # df = pd.DataFrame({
#     #                     'Request':req,
#     #                     'Timestamp':timest,
#     #                     'Http User Agent':http_user_agent,
#     #                     'Method':method,
#     #                     'Time Local':time_local
#     # })
#     # print(df)

# # Index Name #
# index_name = 'filebeat-*'

# # Query #
# query = {"query": {"match_all": {}}}

# # Size #
# size = 1000

# # Calling Function #
# fetch_data_from_elastic_search(index_name,query,size)

# # from elasticsearch import Elasticsearch

# # Initialize Elasticsearch client
# # es = Elasticsearch([{'host': 'localhost', 'port': 9200}])
# es = Elasticsearch([host],http_auth=(username, password),)

# # Initial search query to start the scroll
# initial_query = {
#     "size": 100,  # Number of results to retrieve per scroll request
#     "query": { "match_all": {}},  # Your query here
#     "sort": ["_doc"]  # Sorting criteria
# }

# # Perform the initial search to get the scroll ID
# initial_results = es.search(index=index_name, body=initial_query, scroll='1m')

# scroll_id = initial_results['_scroll_id']

# # Fetching subsequent batches using the scroll ID
# while True:
#     # Use the scroll API to fetch the next set of results
#     scroll_results = es.scroll(scroll_id=scroll_id, scroll='1m')

#     # Check if there are no more results
#     if not scroll_results['hits']['hits']:
#         break

#     # Process and do something with the scroll_results
#     req = []
#     for hit in scroll_results['hits']['hits']:
#         # Access and handle each individual hit (document) here
#         document = hit['_source']
#         # print(document['request'])
#         try:
#             req.append(document['request'])
#         except:
#             print('NA')
#         # Do something with the document data

#     # Update the scroll ID for the next iteration
#     scroll_id = scroll_results['_scroll_id']

# # Clear the scroll to release resources
# es.clear_scroll(scroll_id=scroll_id)

# df = pd.DataFrame({
#     'Request':req
# })

# print(df)




# Code for identify the IP address, which need to block or not #

import pandas as pd
import numpy as np
from elasticsearch import Elasticsearch
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import matplotlib.pyplot as plt

host = "http://13.232.255.127:9200"

username = "rishang"
password = "DMrs@007"

def create_connection(host,username,password):
    try:
        es = Elasticsearch([host],http_auth=(username, password),)
        print('Connection : ',es.ping())
        fetch_data_from_elastic_search(index_name,query,size)
    except:
        print('Please check Credentials')


def fetch_data_from_elastic_search(index_name,query,size):
    
    # Initialize the scroll
    scroll = '1m'  # Specify the time window for how long the scroll will be kept alive

    es = Elasticsearch([host],http_auth=(username, password),)
    result = es.search(index=index_name, body=query, scroll=scroll, size=size)  # Fetch 1000 documents per scroll
    result_scroll = result['_scroll_id']
    scroll_results = es.scroll(scroll_id=result_scroll, scroll='1m')
    # print(scroll_results)
    req = []
    timest = []
    method = []
    http_user_agent = []
    time_local = []
    up_stream_address = []
    http_referrer = []
    remote_addr = []
    for i in result['hits']['hits']:
        document = i['_source']
        # print(i)
        try:
            print(i['_source'])
            print(i['_source']['remote_addr'])
            remote_addr.append(i['_source']['remote_addr'])
            req.append(i['_source']['request'])
            timest.append(i['_source']['@timestamp'])
            http_user_agent.append(i['_source']['http_user_agent'])
            method.append(i['_source']['method'])
            time_local.append(i['_source']['time_local'])
            # req.append(i['_source']['request'])
            # req.append(i['_source']['request'])
            # req.append(i['_source']['request'])

            # timest.append
            # logs_data.append(i['_source']['@timestamp'])

        except:
            print('NA')
        
    # while True:
    # Use the scroll API to fetch the next set of results
    # scroll_results = es.scroll(scroll_id=scroll_id, scroll='1m')

    # Check if there are no more results
    # if not scroll_results['hits']['hits']:
        # break

    # Process and do something with the scroll_results
    # for hit in scroll_results['hits']['hits']:
        # Access and handle each individual hit (document) here
        # document = hit['_source']
        # Do something with the document data

    # Update the scroll ID for the next iteration
    # scroll_id = scroll_results['_scroll_id']
    df = pd.DataFrame({
                        'request':req,
                        'timestamp':timest,
                        'Http User Agent':http_user_agent,
                        'Method':method,
                        'Time Local':time_local,
                        'Remote Address':remote_addr,
    })
    # print(df)

    # # Algo
    # # Convert '@timestamp' to datetime object
    # log = df
    # log['timestamp'] = pd.to_datetime(log['timestamp'])

    # # Set the timestamp column as the DataFrame index
    # log.set_index('timestamp', inplace=True)

    # # Define the time intervals
    # intervals = ['1M', '1H', '1D', '7D']

    # for interval in intervals:
    #     print("interval-->",interval)
    #     # Group the data by IP address and the current time interval
    #     # groups = log.groupby([pd.Grouper(freq=interval), 'remote_addr']) # OG
        
    #     groups = log.groupby([pd.Grouper(freq=interval), 'Remote Address'])

    #     # Calculate the occurrence count for each IP address within the current time interval
    #     occurrence_count = groups.size().reset_index(name='count')

    #     # Prepare the data for LSTM
    #     scaler = MinMaxScaler()
    #     scaled_data = scaler.fit_transform(occurrence_count[['count']])

    #     # Define the LSTM model
    #     model = Sequential()
    #     model.add(LSTM(64, input_shape=(1, 1))) # OG
        
        
    #     model.add(Dense(1))   # OG
    #     # model.add(Dense(32,activation = 'relu'))
    #     # model.add(Dense(4))
    
    #     # Compile the model
    #     model.compile(optimizer='adam', loss='mean_squared_error') #OG
    #     # Reshape the input data for LSTM (samples, time steps, features)
    #     X = np.reshape(scaled_data, (scaled_data.shape[0], 1, 1)) #OG
    #     # X = np.reshape(scaled_data, (scaled_data.shape[0], 2, 2))
    #     y = scaled_data
        
    #     model.fit(X, y, epochs=10, batch_size=1, verbose=2)

    #     # Predict the anomalies using LSTM reconstruction error
    #     predictions = model.predict(X)  
    #     reconstruction_error = np.abs(predictions - y)
        
    #     # Add the reconstruction error to the occurrence_count dataframe
    #     try:
    #         occurrence_count['reconstruction_error'] = reconstruction_error # OG
    #     except:
    #         print('NA')
        
    #     # Set anomaly threshold
    #     threshold = occurrence_count['reconstruction_error'].mean() + 3 * occurrence_count['reconstruction_error'].std()
        
    #     # Detect anomalies based on the reconstruction error exceeding the threshold
    #     anomalies = occurrence_count[occurrence_count['reconstruction_error'] > threshold]

    #     # Print the detected anomalies for the current interval
    #     print(f"Anomalies for {interval} interval:")
    #     print(anomalies)
    #     try:
    #         if anomalies['count'].iloc[0] > 1000:
    #             print("User should be blocked")
    #         else:
    #             print("No need to block")
    #     except:
    #         print('OK')
        
    # # Reset the index of the DataFrame after the loop
    # log.reset_index(inplace=True)

# Index Name #
index_name = 'filebeat-*'

# Query #
query = {"query": {"match_all": {}}}

# Size #
size = 9900

# Calling Function #
fetch_data_from_elastic_search(index_name,query,size)
