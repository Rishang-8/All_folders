import matplotlib.pyplot as plt
import pandas as pd
# # Your data
# # test = ['true','true','False','True','False','False','True','True','True','False']
df_1 = pd.read_csv(r'C:\Users\John\.vscode\useragent_device_info.csv')
test = df_1['Is Bot']
# # Convert string 'true' and 'False' to boolean values
test = [True if item.lower() == 'True' else False for item in test]

# Count occurrences of True and False
true_count = test.count(True)
false_count = test.count(False)

# Plotting the scatter plot
plt.scatter(['True', 'False'], [true_count, false_count])
plt.xlabel('Boolean Values')
plt.ylabel('Count')
plt.title('Count of True and False Values')
plt.show()


# import matplotlib.pyplot as plt
# from datetime import datetime

# # Your data
# timestamps = ['2023-11-01 08:00:00', '2023-11-02 09:00:00', '2023-11-03 10:00:00', '2023-11-04 11:00:00', '2023-11-05 12:00:00',
#               '2023-11-06 13:00:00', '2023-11-07 14:00:00', '2023-11-08 15:00:00', '2023-11-09 16:00:00', '2023-11-10 17:00:00']
# test = ['true', 'true', 'False', 'True', 'False', 'False', 'True', 'True', 'True', 'False']

# # Convert 'true' and 'False' to boolean values and timestamps to datetime objects
# boolean_values = [True if item.lower() == 'true' else False for item in test]
# timestamps = [datetime.strptime(ts, '%Y-%m-%d %H:%M:%S') for ts in timestamps]

# # Separate True and False indices for plotting
# true_indices = [i for i, value in enumerate(boolean_values) if value]
# false_indices = [i for i, value in enumerate(boolean_values) if not value]

# # Plotting scatter plot
# plt.scatter([timestamps[i] for i in true_indices], [1] * len(true_indices), label='True', color='blue')
# plt.scatter([timestamps[i] for i in false_indices], [0] * len(false_indices), label='False', color='red')

# plt.yticks([0, 1], ['False', 'True'])
# plt.xlabel('Timestamp')
# plt.title('Boolean Values over Time')
# plt.legend()
# plt.show()
