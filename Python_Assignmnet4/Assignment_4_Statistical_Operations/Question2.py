import numpy as np

# Create a 3x3 array with values from 1 to 9
array = np.arange(1, 10).reshape(3, 3)

print("Original Array:")
print(array)

# Calculate mean and standard deviation
mean = np.mean(array)
std = np.std(array)

# Normalize the array
normalized_array = (array - mean) / std

print("\nMean:", mean)
print("Standard Deviation:", std)

print("\nNormalized Array:")
print(normalized_array)