# Bitwise Operators: Used to perform bit-level operations on integers.

# & (AND): Performs bitwise AND.
# | (OR): Performs bitwise OR.
# ^ (XOR): Performs bitwise XOR.
# ~ (NOT): Performs bitwise NOT.
# << (Left Shift): Shifts bits to the left.
# >> (Right Shift): Shifts bits to the right


# Biteise operator
a=10 # (in binary=1010)
b=12 # (in binary=1100)
c=15 # (in binary=1111) {doubt in this line}
d=bin(20)[2:] # syntax to convert decimal into binary.
print(d)
print(a&b)   # output:  8   (1000 in binary) 
print(a|b)   # output:  14  (1110 in binary) 
print(a^b)   # output:  6   (0110 in binary) 
print(~a)    # output: -11  (1011 in binary) 
print(~b)    # output: -13  (1101 in binary) 
print(~c)    # output: -16  (10000 in binary)  {doubt in this line}
print(a>>1)  # output:  5   (0101 in binary) 
print(a<<1)  # output:  20   (10100 in binary) 
print(a<<2)  # output:  40   (00101000 in binary) 
     