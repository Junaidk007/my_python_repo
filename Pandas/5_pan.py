import pandas as pd
import matplotlib as mp
# dataset = pd.read_csv('Pandas\Titanic-Dataset.csv')
# print(dataset.iloc[15:25])
dataset = {
    'Name':['Alice','Junaid', 'Bob'],
    'Age' :[25,26, 18],
    'City':['Delhi', 'Ahra', 'Lucknow']
}
table = pd.DataFrame(dataset, index=['a','b','c'])
print(table)
print()
print(table.loc['a'])
print()
print(table.loc[['a','b'],['Name','City']])
print()
print(table.loc[['a','b','c'],['Age']])
print()
print(table.iloc[[0,1,2],[2]])
print()
print(table.iloc[[0],[2]])
graph = mp.rcParamsOrig(table)