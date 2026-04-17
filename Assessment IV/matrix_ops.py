'''
Description: Program to perform matrix addition, subtraction, and multiplication 
using NumPy with dimension compatibility validation.
'''
import numpy as np

def get_matrix(name):
    rows = int(input(f"Enter rows for {name}: "))
    cols = int(input(f"Enter columns for {name}: "))
    print(f"Enter elements for {rows}x{cols} matrix:")
    
    matrix_data = []
    for i in range(rows):
        # Taking space-separated input for each row
        row = list(map(float, input(f"Row {i+1}: ").split()))
        matrix_data.append(row)
        
    return np.array(matrix_data)

# Main execution
try:
    # Input matrices from user
    mat_a = get_matrix("Matrix A")
    mat_b = get_matrix("Matrix B")

    print("\nMatrix A:\n", mat_a)
    print("Matrix B:\n", mat_b)

    # Validate dimensions for Addition and Subtraction [cite: 24, 25]
    if mat_a.shape != mat_b.shape:
        raise ValueError(f"Addition/Subtraction Error: Shapes {mat_a.shape} and {mat_b.shape} mismatch.")
    
    print("\nAddition (A + B):\n", mat_a + mat_b)
    print("Subtraction (A - B):\n", mat_a - mat_b)

    # Validate dimensions for Multiplication [cite: 24, 25]
    if mat_a.shape[1] != mat_b.shape[0]:
        raise ValueError(f"Multiplication Error: Columns of A ({mat_a.shape[1]}) must match rows of B ({mat_b.shape[0]}).")

    print("\nMultiplication (A x B):\n", np.dot(mat_a, mat_b))

except ValueError as err:
    # Catch and display dimension mismatch exceptions 
    print("Error:", err)
except Exception as e:
    print("An unexpected error occurred:", e)