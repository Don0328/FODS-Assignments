# A program to check whether a number is positive, even, positive odd,
# negative, or negative odd.

num = int(input("Enter a number: "))  # takes integer input from user

if num > 0: #Checks if the number is positive
    if num % 2 == 0: #Checks if remainder is zero or not.
        print("The number is Positive Even.") # prints if remainder is zero
    else: # executes if remainder is not zero
        print("The number is Positive Odd.")
elif num < 0: # executes if num is less than zero.
    if num % 2 == 0:
        print("The number is Negative Even.")
    else:
        print("The number is Negative Odd.")
else:
    print("The number is Zero.")