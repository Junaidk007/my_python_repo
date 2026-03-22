import pandas as pd

table = {
    'Name' : ['Junaid','Varun','Jai','Rahul'],
    'Id' : [102, 104, 167, 169],
    'Course' : ['BCA_DS', 'BCA_masala', 'BCA_plain', 'BCA_butter'],
    'Year' : ["1st", "1st", "3rd", "2nd"]
}

Stdu_detail = pd.DataFrame(table)

print(Stdu_detail.sort_values(by='Year'),"\n")
print(Stdu_detail['Id'].describe())
# print(Stdu_detail)