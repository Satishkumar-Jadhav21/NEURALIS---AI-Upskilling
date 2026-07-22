import numpy as np
import numpy.ma as ma

# Create a 3x3 array with random integers between 1 and 20
array = np.random.randint(1, 21, size=(3, 3))

print("Original Array:")
print(array)

# Create a mask for the diagonal elements
mask = np.eye(3, dtype=bool)

# Create the masked array
masked_array = ma.masked_array(array, mask=mask)

print("\nMasked Array:")
print(masked_array)

# Calculate the mean of the unmasked elements
mean_value = masked_array.mean()

print("\nMean of Unmasked Elements:")
print(mean_value)

# Replace masked elements with the mean
filled_array = masked_array.filled(mean_value)

print("\nArray after replacing diagonal elements with the mean:")
print(filled_array)