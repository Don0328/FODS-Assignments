# A program to find numbers divisible by 9 but not by 6.

start = int(input("Enter starting number: "))  # takes start input
end = int(input("Enter ending number: "))  # takes end input

for num in range(start, end + 1):  # loops through range
    if num % 9 == 0 and num % 6 != 0:  # checks condition
        print(num)  # prints number if condition is true