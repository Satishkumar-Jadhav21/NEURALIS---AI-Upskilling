import numpy as np

# Create the first 3x4 array with random integers between 1 and 20
array1 = np.random.randint(1, 21, size=(3, 4))

# Create the second 3x4 array with random integers between 1 and 20
array2 = np.random.randint(1, 21, size=(3, 4))

print("Array 1:")
print(array1)

print("\nArray 2:")
print(array2)

# Element-wise Addition
addition = array1 + array2

# Element-wise Subtraction
subtraction = array1 - array2

# Element-wise Multiplication
multiplication = array1 * array2

# Element-wise Division
division = array1 / array2

print("\nAddition:")
print(addition)

print("\nSubtraction:")
print(subtraction)

print("\nMultiplication:")
print(multiplication)

print("\nDivision:")
print(division)