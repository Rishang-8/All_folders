# import matplotlib.pyplot as plt
# from collections import Counter

# # List of HTTP request methods
# http_methods = ["GET", "POST", "POST", "GET", "POST", "GET", "GET", "GET", "POST", "GET",
#                 "GET", "POST", "GET", "POST", "GET", "GET", "GET", "POST", "POST", "GET",
#                 "GET", "GET", "POST", "GET", "GET", "GET", "GET", "POST", "POST", "GET",
#                 "POST", "GET", "GET", "GET", "GET", "POST", "GET", "POST", "GET"]

# # Calculate frequency of each method
# method_frequency = Counter(http_methods)

# # Define custom colors for each method
# colors = ['blue', 'orange', 'green', 'red', 'purple', 'brown', 'pink', 'gray', 'olive', 'cyan']

# # Create a bar chart with legends, different colors, and grid
# methods = list(method_frequency.keys())
# frequencies = list(method_frequency.values())

# plt.bar(methods, frequencies, color=colors, label='Method Frequency')
# plt.xlabel('HTTP Methods')
# plt.ylabel('Frequency')
# plt.title('HTTP Request Methods Frequency')

# # Customize grid style
# plt.grid(color='gray', linestyle='--', linewidth=0.5, alpha=0.5)

# plt.legend()
# plt.show()


# Import the necessary modules 
import numpy as np 
import matplotlib.pyplot as plt 
from sklearn.datasets import load_iris 
from sklearn import svm 
import pandas as pd
df = pd.read_csv(r'C:\Users\John\.vscode\data_20_03_2024.csv')
# print(df_1.head())
df = df['Is Bot'] 
df = load_iris(as_frame=True).frame 
print(df)
X = df[['sepal length (cm)','sepal width (cm)']] 

# Define the model and set the nu parameter 
model = svm.OneClassSVM(nu=0.05) 

# Fit the model to the data 
model.fit(X) 

# Calculate the outlier scores for each point 
scores = model.decision_function(X) 

# Identify the points with the highest outlier scores 
outliers = np.argwhere(scores < np.percentile(scores, 5)) 

# Plot anomly 
colors=['green','red'] 

for i in range(len(X)): 
	if i not in outliers: 
		plt.scatter(X.iloc[i,0], X.iloc[i,1], color=colors[0]) # Not anomly 
	else: 
		plt.scatter(X.iloc[i,0], X.iloc[i,1], color=colors[1]) # anomly 
plt.xlabel('sepal length (cm)',fontsize=13) 
plt.ylabel('sepal width (cm)',fontsize=13)		 
plt.title('Anomly by One-class',fontsize=16)		 
plt.show()
