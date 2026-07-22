import pandas as pd
import numpy as np

# Create random categories
categories = np.random.choice(["A", "B", "C"], size=10)

# Create random values
values = np.random.randint(1, 101, size=10)

# Create the DataFrame
df = pd.DataFrame({
    "Category": categories,
    "Value": values
})

print("Original DataFrame:")
print(df)

# Group by Category and calculate sum and mean
result = df.groupby("Category")["Value"].agg(["sum", "mean"])

print("\nGrouped Data:")
print(result)