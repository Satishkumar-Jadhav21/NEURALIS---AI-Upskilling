import numpy as np

# Create a 6x6 array with values from 1 to 36
array = np.arange(1, 37).reshape(6, 6)

print("Original Array:")
print(array)

# Extract rows 3 to 5 and columns 2 to 4
sub_array = array[2:5, 1:4]

print("\nExtracted Sub-array:")
print(sub_array)