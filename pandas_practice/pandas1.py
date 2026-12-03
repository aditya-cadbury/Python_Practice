#!/usr/bin/python3

import pandas as pd

df = pd.read_csv("/home/aditya-kurup/Downloads/MarketArrivals.csv")
print(df)
print("\n",df.columns,"\n")
obj_col = df.select_dtypes(include = 'object').columns
cat_col = obj_col.to_list()
print(cat_col)

cont_col = []

# Segregating cont columns and the categorical columns
for col in df.columns:
    if col not in cat_col:
        if df[col].nunique() <= 25:
            cat_col.append(col)
        else:
            cont_col.append(col)
print(cat_col,cont_col)


# setting date into a DATE format and also assigning it an index
df['date'] = pd.to_datetime(df['date'])
df.set_index('date',inplace = True)
print(df.isna().sum())
print(df)

# market count for the year 2006 using loc

data = df.loc['2006'].groupby('market').count()
print(data)

print('\nfor the year 2006 and month may -> max quantity by market : ')
print(df.loc['2006-05'].groupby('market')['quantity'].count().sort_values().iloc[-1])
