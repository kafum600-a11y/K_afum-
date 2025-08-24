import random

def number_guessing_game():
    print(" Welcome to the Number Guessing Game!")
    print("Guess the number between 1 and 30.")
    print("You have 3 attempts only.\n")

    # Generate the secret number
    secret_number = random.randint(1, 30)

    # Allow 3 guesses
    for attempt in range(1, 4):
        try:
            guess = int(input(f"Attempt {attempt}/3 → Your guess: "))
        except ValueError:
            print(" Please enter a valid number.")
            continue

        if guess < 1 or guess > 30:
            print(" Your guess must be between 1 and 30.")
            continue

        if guess == secret_number:
            print(f"Correct! You guessed the number in {attempt} attempt(s)!")
            break
        elif guess < secret_number:
            print(" Too low!")
        else:
            print("Too high!")

    else:
        print(f"💡 Game Over! The number was {secret_number}.")

# Run the game
number_guessing_game()