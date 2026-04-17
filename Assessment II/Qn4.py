# PROGRAM: Number Frequency Counter
# Takes a list of numbers and returns a count dictionary
# Function that counts how many times each number appears
def count_frequency(numbers):
    # Create an empty dictionary to store counts
    frequency = {}

    # Loop through each number in the list
    for num in numbers:
        # Check if this number is already in our dictionary
        if num in frequency:
            #Increase its count by 1
            frequency[num] += 1
        else:
            #Add it with count 1
            frequency[num] = 1

    # Return the completed dictionary
    return frequency

#Test with 3 different lists

# List 1
list1 = [1, 2, 2, 3, 3, 3, 4]
print("List 1:", list1)
print("Frequency:", count_frequency(list1))

# List 2
list2 = [10, 20, 10, 30, 20, 10]
print("\nList 2:", list2)
print("Frequency:", count_frequency(list2))

# List 3
list3 = [5, 5, 5, 5, 5]
print("\nList 3:", list3)
print("Frequency:", count_frequency(list3))