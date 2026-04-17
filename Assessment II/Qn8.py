# Input from user
user_input = input("Enter numbers separated by spaces: ")

# Convert input to list of integers
numbers = [int(x) for x in user_input.split()]

print("Original list:", numbers)

# Remove duplicates and sort
unique_sorted = sorted(set(numbers))

print("After removing duplicates and sorting:", unique_sorted)