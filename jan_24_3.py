import pandas as pd
import numpy as np
from elasticsearch import Elasticsearch
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import matplotlib.pyplot as plt
# PREVIOUS #
# host = "http://13.232.255.127:9200"

# username = "rishang"
# password = "DMrs@007"

host = "http://kib.kubewaf.com:9200/"

username = "rishang"
password = "8Hk61>jj#8O5"

def create_connection(host,username,password):
    try:
        es = Elasticsearch([host],http_auth=(username, password),)
        print('Connection : ',es.ping())
        # fetch_data_from_elastic_search(index_name,query,size)
    except:
        print('Please check Credentials')


def fetch_data_from_elastic_search(index_name,query,size):
    
    # Initialize the scroll
    scroll = '1m'

    es = Elasticsearch([host],http_auth=(username, password),)
    result = es.search(index=index_name, body=query, scroll=scroll, size=size)  # Fetch 1000 documents per scroll
    result_scroll = result['_scroll_id']
    scroll_results = es.scroll(scroll_id=result_scroll, scroll='1m')
    
    block = []
    block_1 = []
    req = []
    timest = []
    method = []
    http_user_agent = []
    time_local = []
    up_stream_address = []
    http_referrer = []
    for i in result['hits']['hits']:
        document = i['_source']
        # print(i)
        try:
            block.append(i)
            block_1.append(i['_source'])
            req.append(i['_source']['request'])
            timest.append(i['_source']['@timestamp'])
            http_user_agent.append(i['_source']['http_user_agent'])
            method.append(i['_source']['method'])
            time_local.append(i['_source']['time_local'])
        except:
            print('NA')

    df = pd.DataFrame({
                        'request':req,
                        'timestamp':timest,
                        'Http User Agent':http_user_agent,
                        'Method':method,
                        'Time Local':time_local
    })
    df.to_csv('data_from_es.csv')
    print(df)

        # Algo
    # Convert '@timestamp' to datetime object
    log = df
    log['timestamp'] = pd.to_datetime(log['timestamp'])

    # Set the timestamp column as the DataFrame index
    log.set_index('timestamp', inplace=True)

    # Define the time intervals
    intervals = ['1M', '1H', '1D', '7D']

    for interval in intervals:
        print("interval-->",interval)
        # Group the data by IP address and the current time interval
        # groups = log.groupby([pd.Grouper(freq=interval), 'remote_addr']) # OG
        
        groups = log.groupby([pd.Grouper(freq=interval), 'request'])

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

# Index Name #
index_name = 'filebeat-*'

# Query #
query = {"query": {"match_all": {}}}

# Size #
size = 9995

# Calling Function #
fetch_data_from_elastic_search(index_name,query,size)

