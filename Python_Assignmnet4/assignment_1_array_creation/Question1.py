import numpy as np

# Create a 5x5 array with random integers between 1 and 20
array = np.random.randint(1, 21, size=(5, 5))

print("Original Array:")
print(array)

# Replace the third column (index 2) with 1
array[:, 2] = 1

print("\nArray after replacing the third column with 1:")
print(array)