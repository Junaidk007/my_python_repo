# List is a veriable used to store multiple data types in a single variables
# In Python, a list is a built-in data structure used to store multiple items in a single variable.
# Lists are ordered, mutable (modifiable), and allow duplicate elements. 
# They are defined by enclosing elements in square brackets [], 
# with each item separated by a comma.

print("Percentage calculater")
Marks=[]
print("Method used")
print(type(Marks))
m1=int(input("Enter marks:"))
Marks.append(m1)
m2=int(input("Enter marks:"))
Marks.append(m2)
m3=int(input("Enter marks:"))
Marks.append(m3)
m4=int(input("Enter marks:"))
Marks.append(m4)
m5=int(input("Enter marks:"))
Marks.append(m5)
m6=int(input("Enter marks:"))
Marks.append(m6)
Marks.sort()
print(Marks)
a=sum(Marks)
b=600
c=100
d=(a/b)*c
print("Total subject:",len(Marks))
print("Percentage:",f"{d:.2f}","%")
