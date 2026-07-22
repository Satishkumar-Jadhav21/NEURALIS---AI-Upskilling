import pandas as pd
import numpy as np

# Create a MultiIndex
index = pd.MultiIndex.from_tuples([
    ("A", 1),
    ("A", 2),
    ("B", 1),
    ("B", 2)
], names=["Category", "Number"])

# Create a DataFrame
df = pd.DataFrame(
    {
        "Value": np.random.randint(1, 101, size=4)
    },
    index=index
)

print("Original MultiIndex DataFrame:")
print(df)

# Access all rows of Category A
print("\nRows with Category A:")
print(df.loc["A"])

# Access a specific row
print("\nRow ('B', 2):")
print(df.loc[("B", 2)])

# Slice multiple categories
print("\nRows from Category A to B:")
print(df.loc["A":"B"])