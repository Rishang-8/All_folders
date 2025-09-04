import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(r'C:\Users\John\Downloads\dataset.csv')
data = df['status']
# Sample data
# data = [200, 500, 200, 200, 405, 200, 205, 500, 201, 200, 200, 201]

# Define a threshold to classify the data into two classes
threshold = 300

# Classify data points based on the threshold
classified_data = ["Class 1" if value <= threshold else "Class 2" for value in data]

# Create a scatter plot with different colors for each class
colors = ['blue' if label == "Class 1" else 'red' for label in classified_data]

plt.figure(figsize=(8, 6))
plt.scatter(range(len(data)), data, c=colors, s=100, edgecolor='k', alpha=0.8)

# Customize plot
plt.axhline(y=threshold, color='gray', linestyle='--', label=f'Threshold = {threshold}')
plt.xlabel('Index')
plt.ylabel('Value')
plt.title('Classification Plot')
plt.legend()
plt.xticks(range(len(data)))
plt.grid(True)

# Show the plot
plt.show()
