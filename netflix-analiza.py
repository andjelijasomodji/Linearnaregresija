import pandas as pd
import numpy as np

df=pd.read_csv('data/Netflix_EDA_Project/netflix_titles.csv')
print(df.shape)
df.head()

missing= pd.DataFrame({
    'Broj null': df.isnull().sum(),
    'Procenat': (df.isnull().sum()/len(df) * 100).round(2)
})

print(missing[missing['Broj null'] > 0].sort_values('Broj null', ascending=False))

df['director']=df['director'].fillna('Unknown')
df['cast']=df['cast'].fillna('Unknown')
df['country']=df['country'].fillna('Unknown')
df['rating']=df['rating'].fillna('Unknown')
print(df.isnull().sum())

df['date_added']=pd.to_datetime(df['date_added'].str.strip())
df=df.dropna(subset=['date_added'])

df['year_added']=df['date_added'].dt.year
df['month_added']=df['date_added'].dt.month

print(df.isnull().sum())
print(df.shape)
print(df[['date_added','year_added','month_added']])

df=df.dropna(subset=['duration'])
df['duration_int']=df['duration'].str.extract(r'(\d+)').astype(float)
print(df[['duration', 'duration_int']].head(10))

df['movie_duration']=df[df['type']=='Movie']['duration_int']
df['show_seasons']=df[df['type']=='TV Show']['duration_int']
print(df[['type','duration','movie_duration','show_seasons']].head(10))

df.to_csv('data/netflix_clean.csv', index=False)
print('Sacuvano')