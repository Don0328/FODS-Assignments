# A program to take two integers user-input and calculate addition, 
# multiplication, division, modulus (remainder), and exponentiation.

a = int(input("Enter the first number: "))   # takes first integer input from user
b = int(input("Enter the second number: "))  # takes second integer input from user

addition = a + b              # adds two integers
multiplication = a * b        # multiplies two integers

if b != 0: #  executes if b is not equal to zero
    division = a / b 
    modulus = a % b
else:  #  executes if b is to zero
    division = "Undefined (cannot divide by zero)"
    modulus = "Undefined (cannot divide by zero)"
    
exponentiation = a ** b       # calculates a to the power b

# prints the output of the above calculations

print(f'The addition of given integers is {addition}')
print(f'The multiplication of given integers is {multiplication}')
print(f'The division of given integers is {division}')
print(f'The modulus of given integers is {modulus}')
print(f'The exponentiation of given integers is {exponentiation}')