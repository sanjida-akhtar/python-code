import random 

secret_number = random.randint(1, 10)
attempts = 0

print("Welcome to the number guessing game!")
print("Guess a number between 1 and 10")

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < 1 or guess > 10:
            print("Please guess a number between 1 and 10")
        elif guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Correct! The number was {secret_number}")
            print(f"You guessed it in {attempts} attempt(s)")
            break
    except ValueError:
        print("Invalid input. Please enter a valid input.")