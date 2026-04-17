import random  # imports random module

# Number guessing game

secret_number = random.randint(1, 50)  # generates random number between 1 and 50
attempts = 7  # sets maximum attempts

for i in range(attempts):  # loop runs 7 times
    guess = int(input("Guess the number between 1 and 50: "))  # takes user guess

    if guess > secret_number:  # checks if guess is high
        print("Too high!")
    elif guess < secret_number:  # checks if guess is low
        print("Too low!")
    else:  # executes if guess is correct
        print("Correct! You guessed the number.")
        break  # exits loop if correct

else:  # executes if loop finishes without break
    print("Better luck next time!")