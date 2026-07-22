import numpy as np

# Create a 5x5 array with random integers between 1 and 20
array = np.random.randint(1, 21, size=(5, 5))

print("Original Array:")
print(array)

# Extract the four corner elements using fancy indexing
corner_elements = array[[0, 0, 4, 4], [0, 4, 0, 4]]

print("\nCorner Elements:")
print(corner_elements)