import pandas as pd
import matplotlib.pyplot as plt
df_1 = pd.read_csv(r'C:\Users\John\.vscode\useragent_device_info.csv')
# Sample DataFrame (replace this with your own data)
# data = {'Timestamp':'timestamp','Column_with_True_False':'Is Bot'}
# data = {
#     'Timestamp': ['2023-11-01', '2023-11-02', '2023-11-03', '2023-11-04', '2023-11-05'],
#     'Column_with_True_False': [True, False, True, True, False]
# }

# Convert Timestamp column to datetime
df_1['Timestamp'] = pd.to_datetime(df_1['timestamp'])

# Create DataFrame
df = pd.DataFrame(df_1.head(20))

# Plotting scatter plot based on True and False values in a column
true_indices = df[df['Is Bot']].index
false_indices = df[~df['Is Bot']].index

plt.scatter(df.loc[true_indices, 'Timestamp'], [1] * len(true_indices), label='True', color='blue')
plt.scatter(df.loc[false_indices, 'Timestamp'], [0] * len(false_indices), label='False', color='red')

plt.yticks([0, 1], ['No Bot', 'Bot'])
plt.xlabel('Timestamp')
plt.title('Is Bot vs Timestamp')
plt.legend()
plt.show()
