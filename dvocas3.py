import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb
import statsmodels.api as sm 

from sklearn.model_selection import train_test_split
import statsmodels.formula.api as smf

df = pd.read_csv(r'C:\Users\andje\Downloads\boston.csv')

print('Prvih nekoliko redova: ')
print(df.head())

print('Info o kolonama: ')
df.info()

print('Osnovna statistika: ')
print(df.describe())

df[df['age']>65]

invalid_rm= df[
    df['rm'].astype(str).str.contains('-') |
    df['rm'].astype(str).str.contains('/') |
    df['rm'].astype(str).str.contains(' ')
]
print('Redovi sa nevalidnim karakterima u koloni rm su: ', invalid_rm)

df=df[~df['rm'].astype(str).str.contains(r'[-/ ]', regex=True)]

df['rm']=pd.to_numeric(df['rm'],errors='coerce')
df=df.dropna()

df.info()
print(df.describe())

corr_matrix=df.corr(numeric_only=True).round(2)
plt.figure(figsize=(10,8))
sb.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Korelaciona matrica')
plt.tight_layout()
plt.show()

train_df, test_df= train_test_split(df, test_size=0.2, random_state=42, shuffle=True, stratify=pd.qcut(df['medv'],q=10,
                                    duplicates='drop'))
model_sm = smf.ols(formula='medv ~ lstat', data=train_df).fit()
print(train_df.value_counts(normalize=True))
print(test_df.value_counts(normalize=True))




