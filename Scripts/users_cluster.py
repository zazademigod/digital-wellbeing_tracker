import pandas as pd
from sklearn.cluster import KMeans

path = '..\Scripts\User_app_usage_stats.csv'
df = pd.read_csv(path)

X = df[['Minutes_Spent']]

#we want 3 groups, low, moderate and high usage 
kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
df['Risk_Group'] = kmeans.fit_predict(X)

#calculating the average time and dorting from lowest to highest
cluster_mean = df.groupby('Risk_Group')['Minutes_Spent'].mean().sort_values()

#we sort centers and assign values to each risk group 
dynamic_group_mapping = {
    cluster_mean.index[0]: 'Low usage',
    cluster_mean.index[1]: 'Moderate usage',
    cluster_mean.index[2]: 'High usage'
}
df['Risk_Label'] = df['Risk_Group'].map(dynamic_group_mapping)

print(df.head(10))

df.to_csv('clustered_user_data.csv', index=False)
print('\nSuccess!, clustered data has been generated')
