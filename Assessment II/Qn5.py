# Function to sort names in reverse alphabetical order
def reverse_sort(names):
    # Convert all names to same case for proper sorting
    return sorted(names, key=str.lower, reverse=True)

# Sample list of student names
students = ["Prince", "Suresh", "karuna", "sneha", "Bandana", "Anuza"]

# Call the function
sorted_names = reverse_sort(students)

# Print results
print("Original Names:", students)
print("Reverse Sorted Names:", sorted_names)