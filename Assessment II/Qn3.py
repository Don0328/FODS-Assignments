# PROGRAM: Armstrong Number Checker
# An Armstrong number equals the sum of digits each raised
# to the power of number of digits (e.g. 153 = 1^3 + 5^3 + 3^3)
# Function to check if a string (number) is Armstrong
def is_armstrong(number_str):
    # Find how many digits the number has
    # len() counts characters in a string
    n = len(number_str)

    # Calculate the sum: each digit raised to power n
    total = 0
    for digit in number_str:
        # int(digit) converts the character '1' into number 1
        total += int(digit) ** n  # raise digit to power n and add

    # Compare total to original number
    # int(number_str) converts "153" into 153
    if total == int(number_str):
        return True   # Yes, it's Armstrong
    else:
        return False  # No, it's not

# Ask the user to enter a number (as string so we can count digits)
user_input = input("Enter a number to check: ")

# Call the function and store the result (True or False)
result = is_armstrong(user_input)

# Print the output
if result:
    print(f"{user_input} IS an Armstrong number!")
else:
    print(f"{user_input} is NOT an Armstrong number.")