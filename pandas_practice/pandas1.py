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
# Below are two ways for above question :
print(df.loc['2006-05'].groupby('market')['quantity'].count().max())
print(df.loc['2006-05'].groupby('market')['quantity'].count().sort_values().iloc[-1])



# Grouping and Aggregate
print("\nGrouping with one column : ")
data1 = df.groupby('market')['quantity'].agg(['sum','count','min','max','mean','median'])
print(data1)

print("\nGrouping with Two columns : ")
data2 = df.groupby(['state','market'])['quantity'].agg(['sum','min','max'])
print(data2)

# SQL And Pandas Similarities :

print('\nApplying Function !!!')
''' Defining a Function '''
def qty_greaterThen1000(quantity):
    if quantity>1000:
        return "YESS!!!"
    else:
        return "NOOO!!!"

df['Sal>1000'] = df['quantity'].apply(qty_greaterThen1000)
print(df)



