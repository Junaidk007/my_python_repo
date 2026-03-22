# creating empty list and veriable
guest_list = []
add = None
remove = None
i = 0
j = 1

# giving options to users
# now conditions
while True:
      print("\nGuest List Manager")
      print("1. Add a Guest")
      print("2. Remove a Guest")
      print("3. View All Guests")
      print("4. Exit")

      select = int(input("Enter your choice (1-4): "))

      if select == 1:
         add = input("Enter the guest name: ")
         guest_list.append(add)
         print(f"Guest added: {add}\n",'\n',guest_list)
      
      elif select == 2:
              remove = input("Enter the guest name:\t")
              guest_list.remove(remove)
              print(f"Guest removed: {remove}\n",'\n',guest_list)
       
      elif select == 3:
          if len(guest_list) > 0:
             print("List of guest\n")
             while (i<len(guest_list)):
                 print(f"{j}.",guest_list[i])
                 j += 1
                 i += 1
          else:
               print("List is empty.")

      elif select == 4:
           print("Exiting the guest list")
           break
      
      else:
           print("Envalid input")