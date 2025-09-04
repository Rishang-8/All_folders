# from sklearn.preprocessing import MinMaxScaler
# data = [[-1, 2], [-0.5, 6], [0, 10], [1, 18]]
# scaler = MinMaxScaler()
# print(scaler.fit(data))
# # print(scaler.data_range_)
# print(scaler.transform(data))

import pandas as pd
import numpy as np
# from tensorflow.keras.models import Sequential
log = pd.read_csv(r'C:\Users\John\.vscode\dataset.csv')

# df['timestamp'] = pd.to_datetime(df['timestamp'])
# # print(df['timestamp'])
# df.set_index('timestamp',inplace=True)

# intervals = ['1M', '1H', '1D', '7D']


# 

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import matplotlib.pyplot as plt

# Load the dataset
# log = pd.read_csv('D:\Prem swaroop\Prophaze\pth\prophaze_01-07-2023_13-07-2023.csv')

# Remove missing values
log = log.fillna('')

# Drop unwanted columns
# log.drop(columns='remote_user', axis=1, inplace=True)

# Convert '@timestamp' to datetime object
log['timestamp'] = pd.to_datetime(log['timestamp'])

# Set the timestamp column as the DataFrame index
log.set_index('timestamp', inplace=True)

# Define the time intervals
intervals = ['1M', '1H', '1D', '7D']

for interval in intervals:
    print("interval-->",interval)
    # Group the data by IP address and the current time interval
    # groups = log.groupby([pd.Grouper(freq=interval), 'remote_addr']) # OG
    # groups = log.groupby([pd.Grouper(freq=interval), 'http_user_agent'])
    # groups = log.groupby([pd.Grouper(freq=interval), 'http_referrer'])
    groups = log.groupby([pd.Grouper(freq=interval), 'request'])

    # Calculate the occurrence count for each IP address within the current time interval
    occurrence_count = groups.size().reset_index(name='count')

    # Prepare the data for LSTM
    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(occurrence_count[['count']])

    # Define the LSTM model
    model = Sequential()
    model.add(LSTM(64, input_shape=(1, 1),activation = 'relu',return_sequences = True)) # OG
    # model.add(LSTM(64, input_shape=(2,1)))
    
    # model.add(Dense(1))   # OG
    model.add(Dense(32, activation='relu'))
    model.add(Dense(16, activation='relu'))
    model.add(Dense(8, activation='softmax'))
 
    # Compile the model
    # model.compile(optimizer='adam', loss='mean_squared_error') #OG
    model.compile(optimizer='adam', loss='mean_squared_error',metrics = ['accuracy'])
    # model.summary()
    # Reshape the input data for LSTM (samples, time steps, features)
    X = np.reshape(scaled_data, (scaled_data.shape[0], 1, 1)) #OG
    # X = np.reshape(scaled_data, (scaled_data.shape[0], 2, 2))
    y = scaled_data



    # Fit the LSTM model
    # model.fit(X, y, epochs=10, batch_size=1, verbose=2)  # OG
    model.fit(X, y, epochs=10, batch_size=1, verbose=2)

    # Predict the anomalies using LSTM reconstruction error
    predictions = model.predict(X)
    reconstruction_error = np.abs(predictions - y)
    print("reconstruction_error-> ",reconstruction_error)
    # value_1 = reconstruction_error[0][0]
    # value_2 = reconstruction_error[0][1]
    # Add the reconstruction error to the occurrence_count dataframe
    # occurrence_count['reconstruction_error'] = reconstruction_error # OG
    occurrence_count['reconstruction_error'] = reconstruction_error
    # print("occurrence_count -> ",occurrence_count)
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


