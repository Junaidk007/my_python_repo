# sum = 0
# num = int(input("Enter the number: "))
# while num > 0:
#     sum = sum + num % 10 
#     num = num // 10
# print(sum)

rev = 0
num = int(input("Enter the number: "))
while num > 0:
    digit = num % 10 
    rev = 10 * rev + digit 
    num = num // 10
print(rev)


