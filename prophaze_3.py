# import matplotlib.pyplot as plt
# import pandas as pd
# data = pd.read_csv(r'C:\Users\John\Downloads\dataset.csv')
# data_1 = data['status']
# # data = [200, 200, 200, 200, 205, 200, 205, 200, 201, 200, 200, 201]

# def classify_number(number):
#     if number <= 200:
#         return "Class A"
#     else:
#         return "Class B"

# # Separate data and classify into two lists for plotting
# class_a_numbers = [number for number in data_1 if classify_number(number) == "Class A"]
# class_b_numbers = [number for number in data_1 if classify_number(number) == "Class B"]

# # Plot the data points
# plt.scatter(class_a_numbers, [0] * len(class_a_numbers), label="Class A", color='blue')
# plt.scatter(class_b_numbers, [0] * len(class_b_numbers), label="Class B", color='red')

# plt.xlabel('Data Points')
# plt.ylabel('Class')
# plt.title('Classification Plot')
# plt.legend()

# plt.show()


# ---------------------- # K mean clustering Working
# import pandas as pd
# from sklearn.cluster import KMeans
# import matplotlib.pyplot as plt

# # # Load your dataset into a DataFrame
# # # df = pd.read_csv('your_dataset.csv')
# df = pd.read_csv(r'C:\Users\John\Downloads\dataset_final.csv')
# print(df)
# df = df.head(1000)

# # Choose the single feature for clustering
# feature = 'block'  # Replace with the actual column name

# # Reshape the feature column to a 2D array (required format for KMeans)
# data_for_clustering = df[feature].values.reshape(-1, 1)

# # Choose the number of clusters
# num_clusters = 3

# # Initialize the KMeans model
# model = KMeans(n_clusters=num_clusters)

# # Perform clustering on the data
# cluster_labels = model.fit_predict(data_for_clustering)

# # Add cluster labels as a new column in the DataFrame
# df['cluster'] = cluster_labels

# # Visualize clusters
# plt.scatter(range(len(df)), df[feature], c=df['cluster'], cmap='viridis')
# plt.title("K-Means Clustering with Single Feature")
# plt.xlabel("Data Point Index")
# plt.ylabel('Bot/ No Bot')
# plt.show()

# ------------------------------# SVM Working

# import pandas as pd
# from sklearn.svm import OneClassSVM
# import matplotlib.pyplot as plt

# # Load your dataset into a DataFrame
# # df = pd.read_csv('your_dataset.csv')

# # Choose the specific feature for anomaly detection
# feature_to_detect = 'block'  # Replace with the actual column name

# # Reshape the feature column to a 2D array (required format for OneClassSVM)
# data_to_detect = df[feature_to_detect].values.reshape(-1, 1)

# # Initialize the OneClassSVM model
# model = OneClassSVM(nu=0.05)  # Adjust nu based on your data

# # Train the model on the data
# model.fit(data_to_detect)

# # Predict anomalies (1 for normal, -1 for anomaly)
# anomaly_predictions = model.predict(data_to_detect)

# # Add predictions as a new column in the DataFrame
# df['anomaly_prediction'] = anomaly_predictions

# # Visualize anomalies
# plt.scatter(range(len(df)), df[feature_to_detect], c=df['anomaly_prediction'], cmap='viridis')
# plt.title("Anomaly Detection using One-Class SVM")
# plt.xlabel("Data Point Index")
# plt.ylabel('Bot/ No Bot')
# plt.show()



# --------------------------#
# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import classification_report

# # Load your dataset into a DataFrame
# # df = pd.read_csv('your_dataset.csv')
# df = pd.read_csv(r'C:\Users\John\Downloads\dataset_final.csv')

# # Assume 'bot' is the target variable and other features are used for prediction
# X = df.drop('block', axis=1)  # Features
# y = df['block']  # Target variable

# # Split the data into training and testing sets
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# # Initialize the Random Forest Classifier
# model = RandomForestClassifier()

# # Train the model
# model.fit(X_train, y_train)

# # Make predictions on the testing data
# y_pred = model.predict(X_test)

# # Evaluate the model
# print(classification_report(y_test, y_pred))

