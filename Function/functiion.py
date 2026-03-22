# Function: It is a set of instructioon that perform a specific task
num = (input("Enter the number: \n"))
num = (input("Enter the number: \n"))

def even(num):
   if type(num) == int: 

     if num % 2 == 0:
       return "even"
     else:
       return "odd"
   
   else:
      return "it is a string"
   
print(even(num))
  
if type(num) == int:
  for i in range (1,num+1):
    x = even(i) 
    print(i,x)
else:
    print("it is a string")    