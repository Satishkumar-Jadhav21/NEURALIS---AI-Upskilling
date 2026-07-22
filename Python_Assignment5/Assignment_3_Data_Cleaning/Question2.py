import pandas as pd
import numpy as np

# Create a DataFrame with random integers
data = np.random.randint(1, 21, size=(6, 4))

# Create the DataFrame
df = pd.DataFrame(data, columns=["A", "B", "C", "D"])

print("Original DataFrame:")
print(df)

# Introduce NaN values
df.loc[1, "B"] = np.nan
df.loc[3, "D"] = np.nan
df.loc[5, "A"] = np.nan

print("\nDataFrame with NaN values:")
print(df)

# Drop rows containing any NaN values
clean_df = df.dropna()

print("\nDataFrame after dropping rows with NaN values:")
print(clean_df)