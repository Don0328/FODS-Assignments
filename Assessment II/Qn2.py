# PROGRAM: Math Functions (Separate for Each Operation)
# Each operation has its own function
# ADDITION function: takes two numbers, returns their sum
def add(a, b):
    return a + b  # 'return' sends the result back to whoever called this

# MULTIPLICATION function: returns product
def multiply(a, b):
    return a * b

# DIVISION function: returns normal division (decimal result)
def divide(a, b):
    return a / b

# FLOOR DIVISION function: returns result WITHOUT decimals (rounded down)
# Example: 7 // 2 = 3 (not 3.5)
def floor_divide(a, b):
    return a // b

# EXPONENTIATION function: returns a raised to power b
# Example: exp(2, 3) = 2**3 = 8
def exp(a, b):
    return a ** b

# Ask the user for two numbers
num1 = float(input("Enter first number:  "))
num2 = float(input("Enter second number: "))

# Call each function and print the result
print("\n===== RESULTS =====")
print(f"Addition:       {add(num1, num2)}")
print(f"Multiplication: {multiply(num1, num2)}")
print(f"Division:       {divide(num1, num2)}")
print(f"Floor Division: {floor_divide(num1, num2)}")
print(f"Exponentiation: {exp(num1, num2)}")