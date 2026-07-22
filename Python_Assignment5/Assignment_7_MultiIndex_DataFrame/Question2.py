import pandas as pd
import numpy as np

# Create a MultiIndex
index = pd.MultiIndex.from_tuples(
    [
        ("A", "X"),
        ("A", "Y"),
        ("B", "X"),
        ("B", "Y"),
        ("C", "X"),
        ("C", "Y")
    ],
    names=["Category", "SubCategory"]
)

# Create the DataFrame
df = pd.DataFrame(
    {
        "Value": np.random.randint(10, 101, size=6)
    },
    index=index
)

print("Original MultiIndex DataFrame:")
print(df)

# Sum of values for each Category
category_sum = df.groupby(level="Category").sum()

print("\nSum of Values for Each Category:")
print(category_sum)

# Sum of values for each Category and SubCategory
subcategory_sum = df.groupby(level=["Category", "SubCategory"]).sum()

print("\nSum of Values for Each Category and SubCategory:")
print(subcategory_sum)