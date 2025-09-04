import pandas as pd
make = ['Toyota','Honda','BMW','Nissan','Toyota','Honda','Honda','Toyota','Nissan']
colour = ['White','Red','Blue','Black','White','Green','Blue','Blue','White','White']
odometer = [150043,87899,32549,11179,213095,99213,45698,54738,60000,31600]
# print(odometer)
doors = [4,4,3,5,4,4,4,4,4,4]
price = [4000,5000,7000,22000,3500,4500,7500,7000,6250,9700]
make_1 = []
colour_1 = []
for i in make:
    make_1.append(i)
for i in colour:
    colour_1.append(i)
df = pd.DataFrame({
                'Make':make,
                'Colour':colour
})
df.to_csv
print(df)