'''
Description: This program generates a NumPy array and calculates 
the total sum, mean, largest, and smallest values.
'''
import numpy as np

# Create the array
numbers = np.array([10, 20, 30, 40, 50])

# Perform operations
total_sum = np.sum(numbers)
mean_val = np.mean(numbers)
max_val = np.max(numbers)
min_val = np.min(numbers)

# Print results
print("Array:", numbers)
print("Total Sum:", total_sum)
print("Mean Value:", mean_val)
print("Largest Value:", max_val)
print("Smallest Value:", min_val)