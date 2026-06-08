import random

print("Welcome to Number Guessing Game!")
print("I have chosen a number between 1 and 100.")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too Low! Try a higher number.")
        elif guess > secret_number:
            print("Too High! Try a lower number.")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts.")
            break

    except ValueError:
        print("Please enter a valid number.")
