import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb
import statsmodels.api as sm
import statsmodels.formula.api as smf
from sklearn.model_selection import train_test_split
from statsmodels.stats.outliers_influence import variance_inflation_factor

df=pd.read_csv(r'C:\Users\andje\Downloads\fastfood.csv')
print(df.head())
print(df.shape)
df.info()
print(df.describe())

df=df[df['total_fat']<=125]
print(df.shape)
print(df['total_fat'].max())

print(df.isnull().sum())
for col in df.select_dtypes(include='object').columns:
    print(f'\nKolona: {col}')
    print(df[col].unique())

df['restaurant']=df['restaurant'].replace(['-',' '], np.nan)
df['cal_fat']=df['cal_fat'].replace(' ',np.nan)
df['protein']=df['protein'].replace(' ', np.nan)

df['cal_fat']=pd.to_numeric(df['cal_fat'], errors='coerce')
df['protein']=pd.to_numeric(df['protein'], errors='coerce')

print(df.isnull().sum())

df=df.dropna(subset=['protein','restaurant'])
df['cal_fat']=df['cal_fat'].fillna(df['cal_fat'].median())
df['fiber']=df['fiber'].fillna(df['fiber'].median())
print(df.isnull().sum())

df = df.drop(columns=['calcium'])
print(df.isnull().sum())
print(df.shape)