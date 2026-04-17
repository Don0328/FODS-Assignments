# A function that takes 2 integers and shows 4 operations
# Define the function;'def' means we're creating a function
# 'a' and 'b' are the two numbers we'll pass in
def math_operations(a, b):
    # Print all 4 results inside the function
    print(f"Sum:        {a + b}")         # Addition
    print(f"Difference: {a - b}")         # Subtraction
    print(f"Product:    {a * b}")         # Multiplication
    print(f"Quotient:   {a / b}")         # Division

# Ask the user for two whole numbers
num1 = int(input("Enter first integer:  "))
num2 = int(input("Enter second integer: "))

# Call (run) the function with the user's numbers
print("\n===== RESULTS =====")
math_operations(num1, num2)