import pandas as pd
import numpy as np

# Create a DataFrame with random integers
data = np.random.randint(1, 11, size=(6, 3))

# Create the DataFrame
df = pd.DataFrame(data, columns=["A", "B", "C"])

print("Original DataFrame:")
print(df)

# Create a new column using a lambda function
df["Total"] = df.apply(lambda row: row["A"] + row["B"] + row["C"], axis=1)

print("\nDataFrame after adding Total column:")
print(df)