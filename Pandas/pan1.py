import numpy as np
import pandas as pd

# creating dictionary
 
dict = {
    'Name' : ['Junaid','Simbha','Max','Rohan'],
    'Rank' : [1,4,3,2],
    'Percentage' : ['99%','80%','90%','95%']
}

# converting dictionary into dataframe or table form 

df = pd.DataFrame(dict)
print(df)

# to export data table without index

df.to_csv('frnd.csv',index=False)

dict1 = {
    'Subject' : ['Python','DBMS','A.I.','Maths'],
    'Rank' : [21,15,12,23],
    'Grade' : ['B','C','D','A']
} 
# to describe data's numerical value

df1 = pd.DataFrame(dict1)
print('\n',df1.describe())

# to change value of elements in table

print('\n',df1)
# to update single element

df1.loc[[2], 'Subject'] = 'FCPC'
print('\n',df1)
# to update multiple elements

df1.iloc[2] = ['CE' ,23, 'A']
print('\n',df1)

# exporting data from csv or other

train = pd.read_csv('train.csv')
# print('\n',train)

ndf = pd.DataFrame(np.random.rand(10,5), index=np.arange(100,110))
print(ndf)