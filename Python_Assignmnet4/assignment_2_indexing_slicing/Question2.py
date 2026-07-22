import numpy as np

# Create a 5x5 array with random integers between 1 and 20
array = np.random.randint(1, 21, size=(5, 5))

print("Original Array:")
print(array)

# Extract border elements
top_row = array[0, :]
bottom_row = array[-1, :]
left_column = array[1:-1, 0]
right_column = array[1:-1, -1]

print("\nBorder Elements:")

print("Top Row:")
print(top_row)

print("\nBottom Row:")
print(bottom_row)

print("\nLeft Column:")
print(left_column)

print("\nRight Column:")
print(right_column)