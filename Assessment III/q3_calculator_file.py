'''
Program: Perform operations and save results with date & time
'''

import datetime

filename = "results.txt"

while True:
    # Take numbers
    numbers = list(map(int, input("Enter numbers: ").split()))

    # Perform operations
    addition = sum(numbers)
    multiplication = 1

    for n in numbers:
        multiplication *= n

    # Avoid division error
    try:
        division = numbers[0] / numbers[1]
    except:
        division = "Not possible"

    subtraction = numbers[0] - numbers[1]

    # Get current time
    now = datetime.datetime.now()

    # Save to file
    with open(filename, "a") as file:
        file.write(f"\nTime: {now}\n")
        file.write(f"Numbers: {numbers}\n")
        file.write(f"Addition: {addition}\n")
        file.write(f"Subtraction: {subtraction}\n")
        file.write(f"Multiplication: {multiplication}\n")
        file.write(f"Division: {division}\n")

    # Ask user
    choice = input("Continue? (yes/no): ")

    if choice.lower() == "no":
        break

# Display file content
print("\nSaved Results:\n")
with open(filename, "r") as file:
    print(file.read())