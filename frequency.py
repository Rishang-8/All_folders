import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

df = pd.read_csv(r'C:\Users\John\.vscode\data_16_01_2024.csv')
print(df)
status = df['status']
method = df['method']

# http_methods = method

# method_frequency = Counter(http_methods)

# methods = method_frequency.keys()
# frequencies = method_frequency.values()

# colors = ['blue', 'orange', 'green', 'red', 'purple', 'brown', 'pink', 'gray', 'olive', 'cyan']


# plt.bar(methods, frequencies, color = colors,label='Method Frequency')
# plt.xlabel('HTTP Methods')
# plt.ylabel('Frequency')
# plt.title('HTTP Request Methods Frequency')
# plt.grid(color='gray', linestyle='--', linewidth=0.5, alpha=0.5)
# plt.legend()
# plt.show()


http_methods = status

method_frequency = Counter(http_methods)

methods = method_frequency.keys()
frequencies = method_frequency.values()

colors = ['blue', 'orange', 'green', 'red', 'purple', 'brown', 'pink', 'gray', 'olive', 'cyan']


plt.bar(methods, frequencies, color = colors,label='Method Frequency')
plt.xlabel('HTTP Methods')
plt.ylabel('Frequency')
plt.title('HTTP Request Methods Frequency')
plt.grid(color='gray', linestyle='--', linewidth=0.5, alpha=0.5)
plt.legend()
plt.show()

