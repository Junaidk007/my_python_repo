# Making list to show numbers
Num_list = []

# Asking name just for fun
Name = input("Can I know your name\n:")
print()
print(f"Hello! {Name}\nPlease enter 3 numbers.")

# Taking input form user
Num_1 = int(input(":"))
Num_2 = int(input(":"))
Num_3 = int(input(":"))

# Adding number to list
Num_list.append(Num_1)
Num_list.append(Num_2)
Num_list.append(Num_3)

# More fun adding time laps
print("Loading....")
import time
time.sleep(3)
print()
print("Here is your answer.")

# Printing the entered numbers
print()
print("Entered numbers are: ",Num_list)

# Making Nested if condition
if (Num_1 >= Num_2 >= Num_3):
    print("Gretest number is: ",Num_1)
elif (Num_2 >= Num_1 >= Num_3):
    print("Gretest number is: ",Num_2) 
elif (Num_3 >= Num_1 >= Num_2):
    print("Gretest number is: ",Num_3)     

print()
print(f"Nice to meet you {Name} (:")
print()