import time

# Initialize attempt counter
attempts = 0

# Loop until correct email and password are entered
while attempts < 3:
    email = input("Enter the email_id: ")
    password = input("Enter your password: ")

    # Check if email and password are correct
    if email == "bbdu@gmail.com" and password == "1234":
        print("Welcome to Bbdu")
        break

    # Check if email or password is incorrect
    else:
        attempts += 1  # Increment the attempt counter

        if email != "bbdu@gmail.com" and password != "1234":
            print("Incorrect email_id and password")
        elif email == "bbdu@gmail.com" and password != "1234":
            print("Incorrect password")
        elif email != "bbdu@gmail.com" and password == "1234":
            print("Incorrect email_id")

    # After 2 incorrect attempts, pause for 60 seconds
    if attempts == 2:
        print("Too many incorrect attempts. Please wait 10 seconds.")
        time.sleep(10)  # Pausing for 60 seconds
        attempts = 0  # Reset the attempt counter after pause
