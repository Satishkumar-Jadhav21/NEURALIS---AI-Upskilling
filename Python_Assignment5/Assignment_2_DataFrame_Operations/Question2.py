import pandas as pd
import numpy as np

# Create a DataFrame with random integers
data = np.random.randint(1, 11, size=(4, 3))

# Create the DataFrame
df = pd.DataFrame(data, columns=["A", "B", "C"])

print("Original DataFrame:")
print(df)

# Compute row-wise sum
row_sum = df.sum(axis=1)

# Compute column-wise sum
column_sum = df.sum(axis=0)

print("\nRow-wise Sum:")
print(row_sum)

print("\nColumn-wise Sum:")
print(column_sum)