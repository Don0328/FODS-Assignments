# A program to compute factorial of a positive integer.

num = input("Enter a positive integer: ")  # takes input as string

if num.isdigit():  # checks if input contains only digits
    num = int(num)  # converts string to integer

    if num >= 0:  # checks if number is non-negative
        factorial = 1  # initializes factorial as 1

        for i in range(1, num + 1):  # loops from 1 to number
            factorial *= i  # multiplies factorial by i

        print(f"Factorial of {num} is {factorial}")  # prints result
    else:
        print("Invalid input! Please enter a positive integer.")
else:
    print("Invalid input! Please enter a positive integer.")