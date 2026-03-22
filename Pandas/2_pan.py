
import pandas as pd
std_dist = {
    'Name' : ['Nitesh', 'Junaid', 'Rahul', 'Jai', 'Bipender'],
    'iq' : [100, 20, 90, 10, 50],
    'Marks' : [100, 20, 90, 10, 50],
    'Packeges' : [100, 20, 90, 10, 50]
}
std = pd.DataFrame(std_dist)
print(std)
print()

std_table = {
    'Name' : ['Dipanshu', 'Junaid', 'Jai', 'Bipender'],
    'Python':[9, 20, 21, 8],
    'Dbms' : [7, 15, 22, 9],
    'FCPC' : [9, 23, 27, 12]
}
stduent = pd.DataFrame(std_table)
stduent.set_index('Name', inplace=True)
print(stduent)
print()

Emp = [[9, 20, 21, 8],[7, 15, 22, 9], [9, 23, 27, 12]]
Emp_details = pd.DataFrame(Emp, columns= ['Python','FCPC','DBMS','AI'])
print(Emp_details)
