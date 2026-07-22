import pandas as pd
import numpy as np

# Create a DataFrame with random integers
data = np.random.randint(1, 11, size=(5, 3))

# Create the DataFrame
df = pd.DataFrame(data, columns=["A", "B", "C"])

print("Original DataFrame:")
print(df)

# Create a new column as the product of columns A and B
df["Product"] = df["A"] * df["B"]

print("\nDataFrame after adding Product column:")
print(df)