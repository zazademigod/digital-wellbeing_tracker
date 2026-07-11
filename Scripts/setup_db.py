import sqlite3
import pandas as pd

#connect to the database(this line of ode will automatically create the database if it does not exist)
connection = sqlite3.connect("../data/wellbeing.db")
cursor = connection.cursor()

#Defining the schematics of the database 
cursor.execute('''
    CREATE TABLE IF NOT EXISTS user_usage (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_ID INTEGER,
        App_Category TEXT,
        Minutes_Spent INTEGER,
        Risk_Label TEXT,
        Intervention TEXT
)
''')


#loading the existing data into a pandas dataframe
df = pd.read_csv('../data/intervention_data.csv')

#Migtating the data from the dataframe into the database
df.to_sql('user_usage', connection, if_exists='replace', index=False)

print('Database creation and migration successful!')

connection.close()