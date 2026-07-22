import pandas as pd
import numpy as np

# Create a DataFrame with random integers
data = np.random.randint(1, 101, size=(3, 3))

# Create the DataFrame with custom row and column labels
df = pd.DataFrame(data,
                  columns=["A", "B", "C"],
                  index=["X", "Y", "Z"])

print("DataFrame:")
print(df)

# Access the element at row 'Y' and column 'B'
value = df.loc["Y", "B"]

print("\nElement at row 'Y' and column 'B':")
print(value)