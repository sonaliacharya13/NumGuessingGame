import random

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Initialize number of attempts
attempts = 0

while True:
    # Take input from user
    guess = int(input("Enter your guess: "))
    attempts += 1

    # Compare guess with the secret number
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"🎉 Congratulations! You guessed the number {secret_number} correctly in {attempts} attempts.")
        break
