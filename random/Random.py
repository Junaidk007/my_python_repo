import random

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)

# Initialize a variable to store the user's guess
user_guess = None

print("Guess the number (between 1 and 100):")

# Loop until the user guesses the correct number
while user_guess != random_number:
    # Take input from the user
    user_guess = int(input("Enter your guess: "))

    # Check if the guess is too high, too low, or correct
    if user_guess > random_number:
        print("Too high! Try again.")
    elif user_guess < random_number:
        print("Too low! Try again.")
    else:
        print("Congratulations! You guessed the right number.")

