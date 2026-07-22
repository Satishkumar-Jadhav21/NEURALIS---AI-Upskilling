import pandas as pd
import numpy as np

# Create a DataFrame with random integers
data = np.random.randint(1, 11, size=(5, 3))

# Create the DataFrame
df = pd.DataFrame(data, columns=["A", "B", "C"])

print("Original DataFrame:")
print(df)

# Apply a function to double every value
df = df.apply(lambda x: x * 2)

print("\nDataFrame after doubling the values:")
print(df)