import numpy as np

# Create a 3x3 array with random integers between 1 and 20
array_2d = np.random.randint(1, 21, size=(3, 3))

# Create a 1D array
array_1d = np.array([10, 20, 30])

print("Original 2D Array:")
print(array_2d)

print("\n1D Array:")
print(array_1d)

# Add the 1D array to each row using broadcasting
result = array_2d + array_1d

print("\nResult after Broadcasting:")
print(result)