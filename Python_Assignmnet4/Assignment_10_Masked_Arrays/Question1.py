import numpy as np
import numpy.ma as ma

# Create a 4x4 array with random integers between 1 and 20
array = np.random.randint(1, 21, size=(4, 4))

print("Original Array:")
print(array)

# Mask all elements greater than 10
masked_array = ma.masked_greater(array, 10)

print("\nMasked Array:")
print(masked_array)

# Compute the sum of unmasked elements
sum_unmasked = masked_array.sum()

print("\nSum of Unmasked Elements:")
print(sum_unmasked)