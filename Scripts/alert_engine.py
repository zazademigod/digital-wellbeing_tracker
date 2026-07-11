import pandas as pd

path = "..\data\clustered_user_data.csv"
df = pd.read_csv(path)

#defining the interventiono logic
def intervention_trigger(row):
    label = row['Risk_Label']
    minutes = row['Minutes_Spent']
    category = row['App_Category']
    
    #high usage logic
    if label =='High usage':
        if minutes > 240:
            return f'BLOCK APP: {category} limit has been exceeded'
        else:
            return 'SEND WARNING: Approaching severe addiction limit'
        
    #moderate usage logic
    elif label == 'Moderate usage':
        if minutes > 120:
            return f'SEND NUDGE: Time to take a quick break from {category}'
        else:
            return 'No action'
        
    #low usage logic
    else:
        return 'No action needed'
    
    #applying the logic to every user

df['Intervention'] = df.apply(intervention_trigger, axis=1)
print(df[['User_ID', 'App_Category', 'Minutes_Spent', 'Risk_Label', 'Intervention']].head(10))

df.to_csv('intervention_data.csv', index=False)
print('\nSuccess!, intervention data has been generated')