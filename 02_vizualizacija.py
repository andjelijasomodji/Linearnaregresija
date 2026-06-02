import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('data/netflix_clean.csv')
print(df.shape)

sns.countplot(data=df, x='type')
plt.title('Movies vs TV Shows')
plt.xlabel('Tip')
plt.ylabel('Broj naslova')
plt.show()

plt.figure(figsize=(12,5))
sns.countplot(data=df, x='rating', order=df['rating'].value_counts().index)
plt.title('Distribucija rejtinga')
plt.xlabel('Rejting')
plt.ylabel('Broj naslova')
plt.xticks(rotation=45)
plt.show()

top_countries=df['country'].value_counts().head()
plt.figure(figsize=(12,5))
sns.barplot(x=top_countries.index, y=top_countries.values)
plt.title('Top 10 zemalja po broju naslova')
plt.xlabel('Zemlja')
plt.ylabel('Broj naslova')
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(12,5))
sns.countplot(data=df, x='year_added', order=sorted(df['year_added'].dropna().unique()))
plt.title('Broj naslova dodato po godini')
plt.xlabel('Godina')
plt.ylabel('Broj naslova')
plt.xticks(rotation=45)
plt.show()

genres=df['listed_in'].str.split(', ').explode()
top_genres=genres.value_counts().head(10)
plt.figure(fgsize=(12,5))
sns.barplot(x=top_genres.values, y=top_genres.index)
plt.title('Top 10 zanrova')
plt.xlabel('Broj naslova')
plt.ylabel('Zanr')
plt.show()

