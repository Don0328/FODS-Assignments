# PROGRAM: Dice Guessing Game
# Computer rolls a dice (1-6), user guesses the value
# Import random to generate a random dice roll
import random
# Roll the dice: random number between 1 and 6
dice_value = random.randint(1, 6)
# Ask the user to guess the dice value
print("A dice has been rolled! Guess the value (1 to 6):")
guess = int(input("Your guess: "))
# Compare guess to actual dice value
if guess == dice_value:
    # Exact match! Show smiling face
    print(f" Correct! The dice showed {dice_value}. You WIN!")

elif abs(guess - dice_value) == 1:
    # 'abs' gives absolute value (ignores negative sign)
    # If difference is exactly 1, they were very close!
    print(f"So close! The dice showed {dice_value}. You were off by 1.")

else:
    # Too far off
    print(f"Wrong! The dice showed {dice_value}. Better luck next time!")