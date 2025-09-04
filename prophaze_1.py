import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file into a DataFrame
# df = pd.read_csv('data.csv')
df = pd.read_csv(r'C:\Users\John\Downloads\New_data_set.csv')

# Count the occurrences of each request method
method_counts = df['Response Type'].value_counts()

# Create a histogram
plt.bar(method_counts.index, method_counts.values, color=['blue', 'green'])
plt.xlabel('Request Method')
plt.ylabel('Count')
plt.title('Histogram of Request Methods')
plt.show()
