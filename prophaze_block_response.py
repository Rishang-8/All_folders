import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv(r'C:\Users\John\Downloads\New_data_set.csv')
request_methods = df['Response Type']

# request_methods = [
#     "GET", "GET", "POST", "GET", "POST", "GET", "GET", "GET",
#     "POST", "GET", "GET", "GET", "GET", "GET", "GET", "GET",
#     "GET", "GET", "POST", "POST", "HEAD", "HEAD"
# ]

values = df['block']

# values = [
#     1, -1, 1, 1, 1, -1, -1, -1, 1, -1, -1, -1, -1, -1, -1,
#     -1, -1, -1, 1, 1, -1, -1
# ]

# Initialize a dictionary to store values for each request method
method_values = {}
for method, value in zip(request_methods, values):
    if method not in method_values:
        method_values[method] = []
    method_values[method].append(value)

# Plotting
plt.figure(figsize=(10, 6))
for method, values in method_values.items():
    plt.plot(values, label=method)

plt.xlabel('Index')
plt.ylabel('Value')
plt.title('Trend of Values for Each Request Method')
plt.legend()
plt.grid(True)
plt.show()
