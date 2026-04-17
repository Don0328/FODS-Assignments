'''
Description: This program takes 12 numbers from the user, 
sorts them, and extracts specific ranges using slicing.
'''

# Get input from user
print("Please enter 12 numbers one by one:")
user_list = []
for i in range(12):
    num = float(input(f"Enter number {i+1}: "))
    user_list.append(num)

# Sort the list
user_list.sort()
print("Sorted List:", user_list)

# Slicing operations
print("Slicing (3-6):", user_list[3:6])
print("Slicing (6-9):", user_list[6:9])
print("Slicing (4-10):", user_list[4:10])