i = 1
while i <=5:
    print(i)
    i += 1

#  sum of 10 digit
# Initialize variables
a=1
total_sum = 0
# Calculating sum of 10 diigits using a while loop
while a<= 10:
    total_sum += a
    a += 1
# Print the calculated sum   
print("The sum of 10 digit is") 
print("Total_sum: ",total_sum) 


# Code for calculating factorial 
# Initialize variables
f = 1
fact = 1

# Take input from the user
num = int(input("Enter a number: "))

# Check if the number is non-negative
if num >= 0:
    # Calculate factorial using a while loop
    while f <= num:
        fact *= f  # Multiply fact by f
        f += 1     # Increment f by 1
    
    # Print the calculated factorial
    print(f"The factorial of {num}")
    print("Factorial: ", fact)
else:
    # If the number is negative, print an error message
    print("Factorial of a number less than 1 does not exist.")
