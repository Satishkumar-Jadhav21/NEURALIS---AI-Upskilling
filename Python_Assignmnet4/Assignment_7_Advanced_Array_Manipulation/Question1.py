import numpy as np

# Create a 3x3 array with values from 1 to 9
array = np.arange(1, 10).reshape(3, 3)

print("Original Array:")
print(array)

# Reshape to (1,9)
row_array = array.reshape(1, 9)

print("\nReshaped to (1,9):")
print(row_array)

# Reshape to (9,1)
column_array = array.reshape(9, 1)

print("\nReshaped to (9,1):")
print(column_array)