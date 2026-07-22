import numpy as np

# Create a 4x4 array with random integers between 1 and 20
array_2d = np.random.randint(1, 21, size=(4, 4))

# Create a 1D array
array_1d = np.array([1, 2, 3, 4])

print("Original 2D Array:")
print(array_2d)

print("\n1D Array:")
print(array_1d)

# Reshape the 1D array into a column vector
column_array = array_1d.reshape(4, 1)

# Subtract the column vector from each column
result = array_2d - column_array

print("\nResult after Broadcasting:")
print(result)