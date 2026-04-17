# A program to display prime numbers in a range,
# and print their count and sum.

# Ask the user to enter the starting number
start = int(input("Enter the starting number: "))

# Ask the user to enter the ending number
end = int(input("Enter the ending number: "))

# Initializing count is zero and This will count how many prime numbers we find
count = 0

#  Initializing total sum is zero and This will store the total sum of prime numbers
total_sum = 0

print("Prime numbers in this range are:")

# Go through each number in the range
for number in range(start, end + 1):

    # Prime numbers are greater than 1
    if number > 1:

        is_prime = True   # First we assume the number is prime

        # Check if the number can be divided by any number before it
        for i in range(2, number):

            if number % i == 0:   # If divisible, it is NOT prime
                is_prime = False
                break

        # If it is still prime, print and count it
        if is_prime:
            print(number)
            count = count + 1
            total_sum = total_sum + number

# After checking all numbers
print("Total prime numbers:", count)
print("Sum of prime numbers:", total_sum)