import pandas as pd

path = '..\Scripts\User_app_usage_stats.csv'
df = pd.read_csv(path)

#calculating the average screen time by minutes
avg_time = df['Minutes_Spent'].mean()
print(f"average screen time is {avg_time: .2f} minutes")

#grouping the data to see which category has the highest screen time
category_total = df.groupby('App_Category')['Minutes_Spent'].sum()
print('\n--- Total usage by category ---')
print(category_total)

#finding th max single usage session in the dataset
max_time = df['Minutes_Spent'].max()
print(f'\nthe highest single session is {max_time} mins')