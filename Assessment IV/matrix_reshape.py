'''
Description: Generates a random array of 12 integers, 
sorts it, and reshapes it into a 3x4 matrix.
'''
import numpy as np

# Generate 12 random integers between 1 and 100
random_array = np.random.randint(1, 101, 12)
print("Original Array:", random_array)

# Sort it
random_array.sort()

# Reshape to 3 rows and 4 columns
matrix_3x4 = random_array.reshape(3, 4)

print("Sorted and Reshaped Matrix (3x4):")
print(matrix_3x4)