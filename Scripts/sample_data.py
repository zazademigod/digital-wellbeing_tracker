import pandas as pd
import random

user_data = []

#Defining types of apps users are using 
app_categories = ['Social', 'Productivity', 'Games', 'Education', 'Health & Fitness']

#Generating random data for 100 fake users
for user_id in range(1, 121):
    category = random.choice(app_categories)
    mins_spent = random.randint(10, 300)

    #Adding the generated data to the user_data list
    user_data.append([user_id, category, mins_spent])

#converting the list to a pd dataframe
df = pd.DataFrame(user_data, columns=['User_ID', 'App_Category', 'Minutes_Spent'])

#saving the table as a csv file
df.to_csv('User_app_usage_stats.csv', index=False)

print(df.head())
print('\nSuccess!, mock data has been generated')