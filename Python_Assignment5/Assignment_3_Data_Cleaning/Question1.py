import pandas as pd
import numpy as np

# Create a DataFrame with random integers
data = np.random.randint(1, 21, size=(5, 3))

# Create the DataFrame
df = pd.DataFrame(data, columns=["A", "B", "C"])

print("Original DataFrame:")
print(df)

# Introduce NaN values
df.loc[1, "A"] = np.nan
df.loc[3, "B"] = np.nan
df.loc[4, "C"] = np.nan

print("\nDataFrame with NaN values:")
print(df)

# Fill NaN values with the mean of each column
df.fillna(df.mean(), inplace=True)

print("\nDataFrame after filling NaN values with column mean:")
print(df)