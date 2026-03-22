email=input("Enter the email_id:")
password=input("Enter your password")
if email== "bbdu@gmail.com" and password=="1234":
    print("Welcome to Bbdu")
#  If passward and email both wrong   
elif email!="bbdu@gmail.com" and password!="1234":
      print("Incorrect email_id and password")
      email=input("Enter the email_id again:") 
      password=input("Enter your password again:")
    
#  If passward is wrong   
elif email=="bbdu@gmail.com" and password != "1234":
    print("Incorrect password")
    password=input("Enter your password again")
   
#  If email is wrong          
elif email!="bbdu@gmail.com" and password=="1234":
      print("Incorrect email_id")
      email=input("Enter the email_id:") 
                                                          
else:
    print("Incorrect crditional")   
