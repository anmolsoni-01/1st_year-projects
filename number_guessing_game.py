import random

number = random.randint(1, 100)

while True:
    guess = input("Guess a number between 1 and 100: ")

    if not guess.isdigit():
        print("Enter a valid number.")
        continue

    guess = int(guess)

    if guess < number:
        print("Too low, try again.")
    elif guess > number:
        print("Too high, try again.")
    else:
        print("Correct! You guessed the number!")
        break
