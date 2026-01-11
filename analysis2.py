import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("cleaned_cafe_sales.csv")


df['Transaction Date'] = pd.to_datetime(df['Transaction Date'])


df = df.dropna(subset=['Transaction Date'])

df['Day_of_Week'] = df['Transaction Date'].dt.day_name()


stats_by_day = df.groupby('Day_of_Week')['Total Spent'].agg(['sum', 'count', 'mean'])
stats_by_day.columns = ['Total Revenue', 'Number of Customers', 'Average Spend']


stats_by_day = stats_by_day.round({'Total Revenue': 2, 'Average Spend': 2})


print(stats_by_day.sort_values(by='Total Revenue', ascending=False))


stats_by_day['Total Revenue'].plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Total Revenue by Day of the Week')
plt.ylabel('Revenue ($)')
plt.xlabel('Day')
plt.tight_layout()
plt.savefig('my_cafe_report.png')
