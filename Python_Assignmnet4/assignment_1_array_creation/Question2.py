import numpy as np

# Create a 4x4 array with values from 1 to 16
array = np.arange(1, 17).reshape(4, 4)

print("Original Array:")
print(array)

# Replace the diagonal elements with 0
np.fill_diagonal(array, 0)

print("\nArray after replacing diagonal elements with 0:")
print(array)