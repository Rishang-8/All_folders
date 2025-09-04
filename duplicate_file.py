import matplotlib.pyplot as plt
from matplotlib.pyplot import scatter
import pandas as pd
import numpy as np

# x = [1,2,3,4]
# y = [11,22,33,44]

# fig, ax = plt.subplots(figsize = (5,5))
# ax.plot(x,y);
# ax.set(title="Simple Plot",
#        xlabel="x-axis",
#        ylabel="Y-axis")
# fig.savefig('fig_1.png')

# ------------------------ #
# plt.plot([1,2,3,4])
# plt.savefig('fig_2.png')

# ------------------------ #

# x = [1,2,3,4]
# y = [11,22,33,44]
# plt.plot(x,y);
# plt.savefig('fig_3.png')

# ------------------------ #
# x = [1,2,3,4]
# fig,ax = plt.subplots()
# ax.plot(x,[50,100,200,250])
# plt.plot();
# plt.show()
# fig.savefig('fig_4.png')

# ------------------------ #

# x = np.linspace(0,10,100)
# print(x)
# plt.plot(x)
# plt.show()

# ------------------------ #
# x = np.linspace(0,10,100)
# fig, ax = plt.subplots()
# ax.plot(x,x**2)
# plt.plot()
# fig.savefig('fig_5.png')
# plt.show()

# 

# x = np.linspace(0,10,100)
# fig, ax = plt.subplots()
# ax.scatter(x,np.exp(x))
# fig.show()
# fig.savefig('fig_6.png')

# 

# x = np.linspace(0,10,100)
# fig, ax = plt.subplots()
# ax.scatter(x,np.sin(x))
# ax.set_title('Sine Wave')
# fig.show()
# fig.savefig('fig_7.png')

# 

# Bar 
nut_butter_prices = {'Almond Butter':10,
                     'Peanut Butter':8,
                     'Cashew Butter':12}
# fig, ax = plt.subplots()
# ax.bar(nut_butter_prices.keys(),nut_butter_prices.values())
# fig.show()

# ax.set(title = 'Nut butter Price bar Graph',xlabel ='Butter Type',ylabel = 'Price')
# fig.savefig('fig_8.png')

# 

# Horizontal Bar
# fig, ax = plt.subplots()
# ax.barh(list(nut_butter_prices.keys()),list(nut_butter_prices.values()))
# ax.set(title = 'Nut butter Price bar Graph',ylabel ='Butter Type',xlabel = 'Price')
# fig.show()
# fig.savefig('fig_9.png')

# 

# Histogram
# x = np.random.randn(1000)
# fig, ax = plt.subplots()
# ax.hist(x);
# ax.set(title = 'Histogram')
# fig.show()
# fig.savefig('fig_10.png')

# 

# Multiple Subplots
# fig, ((ax0,ax1),(ax2,ax3))=plt.subplots(nrows = 2, ncols = 2, figsize = (10,10))
# fig.show()
# fig.savefig('fig_11.png')

# 
# Multiple Subplots
# x = np.random.randn(1000)
# fig, ((ax0,ax1),(ax2,ax3))=plt.subplots(nrows = 2, ncols = 2, figsize = (10,10))
# ax0.scatter(x,np.exp(x))
# ax0.set(title = 'Exponential')
# ax1.scatter(x,np.sin(x))
# ax1.set(title = 'Sin Wave')
# ax2.scatter(x,np.tan(x))
# ax2.set(title = 'Tan Wave')
# ax3.hist(x)
# ax3.set(title = 'Histogram')
# fig.show()
# fig.savefig('fig_12_scatter.png')

make = ['Toyota','Honda','Toyota','BMW','Nissan','Toyota','Honda','Honda','Toyota','Nissan']
colour = ['White','Red','Blue','Black','White','Green','Blue','Blue','White','White']
odometer = [150043,87899,32549,11179,213095,99213,45698,54738,60000,31600]
# print(odometer)
doors = [4,4,3,5,4,4,4,4,4,4]
price = ['$4000','$5000','$7000','$22000','$3500','$4500','$7500','$7000','$6250','$9700']
make_1 = []
colour_1 = []
for i in make:
    make_1.append(i)
for i in colour:
    colour_1.append(i)
df = pd.DataFrame({
                'Make':make,
                'Colour':colour,
                'Odometer':odometer,
                'Doors':doors,
                'Price':price
})
# df.to_csv('cars.csv')
# print(df)
df['Price'] = df['Price'].str.replace('$','',regex=True)
# print(df)
df['Date'] = pd.date_range('1/1/2023',periods=10)
# print(df)
df['Total Sales'] = df['Price'].astype(int).cumsum()
print(df)
df.plot(title='Car Sales',x = 'Date',y = 'Total Sales')
# plt.show()
# fig, ax = plt.subplots()
# ax.scatter(x = df['Total Sales'],y =df['Date'])
# ax.set(title = 'Plot btw Total Sales & Date',xlabel = 'Total Sales', ylabel = 'Date')
# plt.show()
# fig.savefig('fig_13.png')

# fig, ax = plt.subplots()
# ax.scatter(x = df['Odometer'],y = df['Price'])
# ax.set(title = 'Plot btw Odometer & Price',xlabel = 'KM',ylabel = 'Dollar')
# plt.show()
# fig.savefig('fig_14.png')

# Random Values of X is stored N plot
# x = np.random.randn(10,4)
# df_1 = pd.DataFrame(x,columns=['a','b','c','d'])
# # print(df_1)
# df_1.plot.bar()
# plt.show()

# df.plot(x = 'Make',y = 'Odometer',kind='bar')
# plt.show()

# df['Odometer'].plot.hist(bins = 40)
# plt.title('Bar Graph of Odometer in Cars Sales')
# plt.show()

df = pd.read_csv(r'C:\Users\John\.vscode\matplot\heart-disease.csv')
df_1 = pd.read_csv(r'C:\Users\John\.vscode\useragent_device_info.csv')
# print(df.head())
df_1.plot.hist(figsize = (10,30),subplots=True)
df_1.plot(kind='scatter')
plt.show()

# Pyplot is use for quick plot/ Simple plot.
# OO plot is use for Advance plot with detailing.

# df.plot(x = 'age',y='chol',kind='scatter')
# plt.title('Scatter Graph btw Age & Cholesterol')
# plt.show()



# over_50 = df[df['age']>50]
# over_50.plot(x='age',y='chol',kind='scatter')
# plt.title('Scatter Graph btw Age & Cholesterol Over 50 Age')
# # plt.show()


# xyz = df_1['Is Bot']
# xyz.plot(x='age',y='chol',kind='scatter')
# plt.title('Scatter Graph btw Age & Cholesterol Over 50 Age')
# plt.show()

# over_50.plot(x='age',y='chol',kind='scatter',c = 'target')
# plt.title('Scatter Graph btw Age & Cholesterol Over 50 Age')
# plt.show()

# Using OO Method
# fig, ax = plt.subplots(figsize = (10,6))
# ax.set_title('Scatter Plot btw Age & Chol over 50 Ages')
# over_50.plot(kind='scatter',x='age',y='chol',c='target',ax=ax)
# ax.set_xlim(40,80)
# plt.show()

# fig, ax = plt.subplots()
# scatter = ax.scatter(x = df['age'],y = df['chol'], c = df['target'])
# ax.set(title = 'Heart Disease - Age & Chol Scatter Graph', xlabel = 'Age',ylabel = 'Cholesterol')
# ax.legend(*scatter.legend_elements(),title = 'target' )
# # ax.axhline(over_50['chol'].mean(),linestyle = '--')
# fig.savefig('fig_29.png')
# plt.show()

# With mean line
# fig, ax = plt.subplots()
# scatter = ax.scatter(x = df['age'],y = df['chol'], c = df['target'])
# ax.set(title = 'Heart Disease - Age & Chol Scatter Graph', xlabel = 'Age',ylabel = 'Cholesterol')
# ax.legend(*scatter.legend_elements(),title = 'target' )
# ax.axhline(over_50['chol'].mean(),linestyle = '--')
# fig.savefig('fig_30.png')
# plt.show()

# Subplot of Multiple Subplots
# fig, (ax0,ax1) = plt.subplots(nrows=2,ncols=1,figsize = (10,10))
# plt.show()

# Subplot of chol, age thalach
# fig, (ax0,ax1) = plt.subplots(nrows=2,ncols=1,figsize =(10,10) )
# scatter = ax0.scatter(x = over_50['age'],y = over_50['chol'],c = over_50['target'])
# ax0.set(title = 'Heart Disease & Cholesterol Levels',xlabel = 'Age',ylabel = 'Chol')
# ax0.legend(*scatter.legend_elements(),title = 'Target')
# ax0.axhline(y = over_50['chol'].mean(),linestyle = '--')

# scatter = ax1.scatter(x = over_50['age'],y = over_50['thalach'],c = over_50['target'])
# customise ax0
# ax1.set(title = 'Heart Disease & Thalach Levels',xlabel = 'Age',ylabel = 'Thalach');
# Add Legend to ax0
# ax1.legend(*scatter.legend_elements(),title = 'Target')
# Add Mean Line
# ax1.axhline(y = over_50['thalach'].mean(),linestyle = '--');
# fig.savefig('fig_31.png')
# plt.show()



# Share x is use for same ages
# fig, (ax0, ax1) = plt.subplots(nrows = 2, ncols = 1,figsize=(10,10),sharex = True )
# # Add data at ax0
# scatter = ax0.scatter(x = over_50['age'],y = over_50['chol'],c = over_50['target'])
# # customise ax0
# ax0.set(title = 'Heart Disease & Cholesterol Levels',ylabel = 'cholesterol');
# # Add Legend to ax0
# ax0.legend(*scatter.legend_elements(),title = 'Target')
# # Add Mean Line
# ax0.axhline(y = over_50['chol'].mean(),linestyle = '--');

# # Add data at ax1
# scatter = ax1.scatter(x = over_50['age'],y = over_50['thalach'],c = over_50['target'])
# # customise ax1
# ax1.set(title = 'Heart Disease & Max Heart Rate',xlabel = 'Age',ylabel = 'Thalach');
# # Add Legend to ax1
# ax1.legend(*scatter.legend_elements(),title = 'Target')
# # Add Mean Line
# ax1.axhline(y = over_50['thalach'].mean(),linestyle = '--');
# # Add Title to the Figure
# fig.suptitle('Heart Disease Analysis',fontsize = 16,fontweight = 'bold');
# plt.savefig('fig_32.png')
# plt.show()

# 

# Add Style
# plt.style.use('seaborn-v0_8-whitegrid')

# # Share x is use for same ages
# fig, (ax0, ax1) = plt.subplots(nrows = 2, ncols = 1,figsize=(10,10),sharex = True )
# # Add data at ax0
# scatter = ax0.scatter(x = over_50['age'],y = over_50['chol'],c = over_50['target'],cmap = 'winter')
# # customise ax0
# ax0.set(title = 'Heart Disease & Cholesterol Levels',ylabel = 'cholesterol');
# # Add Legend to ax0
# ax0.legend(*scatter.legend_elements(),title = 'Target')
# # Add Mean Line
# ax0.axhline(y = over_50['chol'].mean(),linestyle = '--');

# # Add data at ax1
# scatter = ax1.scatter(x = over_50['age'],y = over_50['thalach'],c = over_50['target'],cmap = 'summer')
# # customise ax1
# ax1.set(title = 'Heart Disease & Max Heart Rate',xlabel = 'Age',ylabel = 'Thalach');
# # Add Legend to ax1
# ax1.legend(*scatter.legend_elements(),title = 'Target')
# # Add Mean Line
# ax1.axhline(y = over_50['thalach'].mean(),linestyle = '--');
# # Add Title to the Figure
# fig.suptitle('Heart Disease Analysis',fontsize = 16,fontweight = 'bold');
# plt.savefig('fig_33.png')
# plt.show()


# 

# Customising x & y axis limitation

# Add Style
# plt.style.use('seaborn-v0_8-whitegrid')

# Share x is use for same ages
# fig, (ax0, ax1) = plt.subplots(nrows = 2, ncols = 1,figsize=(10,10),sharex = True )
# Add data at ax0
# scatter = ax0.scatter(x = over_50['age'],y = over_50['chol'],c = over_50['target'],cmap = 'winter')
# customise ax0
# ax0.set(title = 'Heart Disease & Cholesterol Levels',ylabel = 'cholesterol');
# Add Legend to ax0
# ax0.legend(*scatter.legend_elements(),title = 'Target')
# Add Mean Line
# ax0.axhline(y = over_50['chol'].mean(),linestyle = '--');

# Add data at ax1
# scatter = ax1.scatter(x = over_50['age'],y = over_50['thalach'],c = over_50['target'],cmap = 'summer')
# customise ax1
# ax1.set(title = 'Heart Disease & Max Heart Rate',xlabel = 'Age',ylabel = 'Thalach');
# Add Legend to ax1
# ax1.legend(*scatter.legend_elements(),title = 'Target')
# Add Mean Line
# ax1.axhline(y = over_50['thalach'].mean(),linestyle = '--');
# Add Title to the Figure
# fig.suptitle('Heart Disease Analysis',fontsize = 16,fontweight = 'bold');
# plt.show()