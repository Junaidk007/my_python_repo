for i in range(51):
    print(i)
print("------------------")

# Break condition
for i in range(51):
    if(i == 26):
        break # Exit the loop right now
    print(i)    
print("------------------")

# continue condition
for i in range(51):
    if(i == 25):
        print("----")
        continue # skip this iteration
    print(i)  