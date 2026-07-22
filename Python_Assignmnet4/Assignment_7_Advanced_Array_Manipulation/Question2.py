import numpy as np

# Create a 5x5 array with random integers between 1 and 20
array = np.random.randint(1, 21, size=(5, 5))

print("Original Array:")
print(array)

# Flatten the array
flattened_array = array.flatten()

print("\nFlattened Array:")
print(flattened_array)

# Reshape the flattened array back to 5x5
reshaped_array = flattened_array.reshape(5, 5)

print("\nReshaped Array:")
print(reshaped_array)