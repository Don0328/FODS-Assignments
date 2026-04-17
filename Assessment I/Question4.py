import math  # imports math module to use logarithm functions

# A program to perform different mathematical operations on a number.

num = float(input("Enter a number: "))  # takes number input from user

cube = num ** 3  # calculates cube of the number
cube_root = num ** (1/3)  # calculates cube root of the number
power_6 = num ** 6  # raises number to the power of 6

if num > 0:  # checks if number is positive for logarithm
    natural_log = math.log(num)  # calculates natural logarithm (base e)
    log_base2 = math.log2(num)  # calculates base-2 logarithm
else:  # executes if number is zero or negative
    natural_log = "Undefined (log of non-positive number)"
    log_base2 = "Undefined (log of non-positive number)"

print(f"Cube of the number is {cube}")  # prints cube
print(f"Cube root of the number is {cube_root}")  # prints cube root
print(f"Natural logarithm is {natural_log}")  # prints natural log
print(f"Base-2 logarithm is {log_base2}")  # prints base-2 log
print(f"Number raised to power 6 is {power_6}")  # prints power 6