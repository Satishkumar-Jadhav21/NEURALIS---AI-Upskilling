import numpy as np

# Create a 3x3 matrix
matrix = np.array([
    [4, 2, 1],
    [3, 5, 7],
    [1, 2, 6]
])

print("Original Matrix:")
print(matrix)

# Calculate determinant
determinant = np.linalg.det(matrix)

# Calculate inverse
inverse = np.linalg.inv(matrix)

# Calculate eigenvalues
eigenvalues = np.linalg.eigvals(matrix)

print("\nDeterminant:")
print(determinant)

print("\nInverse Matrix:")
print(inverse)

print("\nEigenvalues:")
print(eigenvalues)