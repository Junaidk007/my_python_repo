num = int(input("\nEnter number: "))
i = 1
sum = 0
sequence = ""
while (i <= num):
    sum += i
    sequence += str(i)
    if i<num:
        sequence += " + "
    i += 1     
print(f"\nSum of first {num} natural numbers are \n\n{sequence} = {sum}\n")