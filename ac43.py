import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    'month_number': [1,2,3,4,5,6,7,8,9,10,11,12],
    'facecream': [2500,2630,2140,3400,3600,2760,2980,3700,3540,1990,2340,2900],
    'facewash': [1500,1200,1340,1130,1740,1555,1120,1400,1780,1890,2100,1760],
    'toothpaste': [5200,5100,4550,5870,4560,4890,4780,5860,6100,8300,7300,7400],
    'bathingsoap': [9200,6100,9550,8870,7760,7490,8980,9960,8100,10300,13300,14400],
    'shampoo': [1200,2100,3550,1870,1560,1890,1780,2860,2100,2300,2400,1800],
    'moisturizer': [1500,1200,1340,1130,1740,1555,1120,1400,1780,1890,2100,1760],
    'total_units': [21100,18330,22470,22270,20960,20140,29550,36140,23400,26670,41280,30020],
    'total_profit': [211000,183300,224700,222700,209600,201400,295500,361400,234000,266700,412800,300200]
})

print(df.head())

plt.figure(figsize=(10,5))
plt.plot(df['month_number'], df['total_profit'],
         linestyle='dotted', marker='o', markerfacecolor='black',
         color='red', linewidth=3)

plt.title("Company Profit per Month")
plt.xlabel("Month Number")
plt.ylabel("Total Profit")
plt.grid(True)
plt.show()

plt.figure(figsize=(12,6))

plt.plot(df['month_number'], df['facecream'], marker='o', linewidth=3, label='Face Cream')
plt.plot(df['month_number'], df['facewash'], marker='o', linewidth=3, label='Face Wash')
plt.plot(df['month_number'], df['toothpaste'], marker='o', linewidth=3, label='Toothpaste')
plt.plot(df['month_number'], df['bathingsoap'], marker='o', linewidth=3, label='Bathing Soap')
plt.plot(df['month_number'], df['shampoo'], marker='o', linewidth=3, label='Shampoo')
plt.plot(df['month_number'], df['moisturizer'], marker='o', linewidth=3, label='Moisturizer')

plt.title("Sales Data of All Products per Month")
plt.xlabel("Month Number")
plt.ylabel("Sales Units")
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(10,6))
bar_width = 0.4

plt.bar(df['month_number'], df['facecream'], width=bar_width, label='Face Cream')
plt.bar(df['month_number'] + 0.4, df['facewash'], width=bar_width, label='Face Wash')

plt.title("Face Cream vs Face Wash Sales per Month")
plt.xlabel("Month Number")
plt.ylabel("Sales Units")
plt.legend()
plt.show()